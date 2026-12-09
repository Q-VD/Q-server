
from dotenv import load_dotenv

from functools import wraps
import os

import re
import unicodedata

import mysql.connector

from argon2 import PasswordHasher
from argon2.exceptions import (
    VerifyMismatchError,
    VerificationError,
    InvalidHashError
)

from flask import (
    Blueprint,
    render_template,
    redirect,
    url_for,
    request,
    session,
    flash,
    abort,
    current_app,
    jsonify
)


partygame_bp = Blueprint("partygame", __name__)

password_hasher = PasswordHasher()

ALLOWED_ROLES = (
    "superadmin",
    "host",
    "content_manager"
)

load_dotenv()


# ==========================================
# DATABASE
# ==========================================

def get_db_connection():

    return mysql.connector.connect(
        host=os.environ["PARTYGAME_DB_HOST"],
        port=int(os.environ.get("PARTYGAME_DB_PORT", 3306)),
        user=os.environ["PARTYGAME_DB_USER"],
        password=os.environ["PARTYGAME_DB_PASSWORD"],
        database=os.environ["PARTYGAME_DB_NAME"]
    )


# ==========================================
# AUTHENTICATION
# ==========================================

def login_required(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        if "user_id" not in session:
            return redirect(url_for("partygame.login"))

        connection = None
        cursor = None

        try:
            connection = get_db_connection()
            cursor = connection.cursor(dictionary=True)

            cursor.execute(
                """
                SELECT id, voornaam, achternaam, email, rol, actief
                FROM users
                WHERE id = %s
                """,
                (session["user_id"],)
            )

            user = cursor.fetchone()

            if (
                not user
                or not user["actief"]
                or user["rol"] not in ALLOWED_ROLES
            ):
                session.clear()
                return redirect(url_for("partygame.login"))

            # Gebruik altijd de actuele rol uit MariaDB.
            session["role"] = user["rol"]
            session["username"] = (
                f"{user['voornaam'] or ''} "
                f"{user['achternaam'] or ''}"
            ).strip() or user["email"]

        except mysql.connector.Error:
            abort(503)

        finally:
            if cursor:
                cursor.close()

            if connection and connection.is_connected():
                connection.close()

        return function(*args, **kwargs)

    return wrapper


def roles_required(*allowed_roles):

    def decorator(function):

        @wraps(function)
        @login_required
        def wrapper(*args, **kwargs):

            if session.get("role") not in allowed_roles:
                abort(403)

            return function(*args, **kwargs)

        return wrapper

    return decorator


# ==========================================
# PUBLIC ROUTES
# ==========================================

@partygame_bp.route("/partygame/join")
def join():

    return render_template(
        "applications/partygame/join.html"
    )


# ==========================================
# LOGIN
# ==========================================

@partygame_bp.route(
    "/partygame/login",
    methods=["GET", "POST"]
)
def login():

    if "user_id" in session:
        return redirect(url_for("partygame.dashboard"))

    if request.method == "POST":

        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        if not email or not password:
            flash("Vul alle velden in.", "error")

        else:

            connection = None
            cursor = None

            try:
                connection = get_db_connection()
                cursor = connection.cursor(dictionary=True)

                cursor.execute(
                    """
                    SELECT *
                    FROM users
                    WHERE LOWER(email) = LOWER(%s)
                    LIMIT 1
                    """,
                    (email,)
                )

                user = cursor.fetchone()

                if (
                    not user
                    or not user["actief"]
                    or user["rol"] not in ALLOWED_ROLES
                ):
                    flash(
                        "Ongeldige inloggegevens of geen toegang.",
                        "error"
                    )

                else:

                    try:
                        password_hasher.verify(
                            user["wachtwoord"],
                            password
                        )

                        if password_hasher.check_needs_rehash(
                            user["wachtwoord"]
                        ):
                            new_hash = password_hasher.hash(password)

                            cursor.execute(
                                """
                                UPDATE users
                                SET wachtwoord = %s
                                WHERE id = %s
                                """,
                                (new_hash, user["id"])
                            )

                            connection.commit()

                        session.clear()
                        session.permanent = True

                        session["user_id"] = user["id"]
                        session["username"] = (
                            f"{user['voornaam'] or ''} "
                            f"{user['achternaam'] or ''}"
                        ).strip() or user["email"]

                        session["role"] = user["rol"]

                        return redirect(
                            url_for("partygame.dashboard")
                        )

                    except (
                        VerifyMismatchError,
                        VerificationError,
                        InvalidHashError,
                        TypeError
                    ):
                        flash(
                            "Ongeldige inloggegevens of geen toegang.",
                            "error"
                        )

            except mysql.connector.Error:
                flash(
                    "Er kon geen verbinding met de database worden gemaakt.",
                    "error"
                )

            finally:
                if cursor:
                    cursor.close()

                if connection and connection.is_connected():
                    connection.close()

    return render_template(
        "applications/partygame/index.html"
    )


# ==========================================
# LOGOUT
# ==========================================

@partygame_bp.route("/partygame/logout")
@login_required
def logout():

    session.clear()

    flash("Je bent uitgelogd.", "success")

    return redirect(url_for("partygame.login"))


# ==========================================
# DASHBOARD
# ==========================================

@partygame_bp.route("/partygame/dashboard")
@roles_required(*ALLOWED_ROLES)
def dashboard():

    return render_template(
        "applications/partygame/dashboard.html",
        username=session.get("username"),
        role=session.get("role"),
        active_players=0,
        active_sessions=0,
        available_games=0,
        sessions=[]
    )


# ==========================================
# CREATE SESSION
# ==========================================

@partygame_bp.route("/partygame/create_session")
@roles_required("superadmin", "host")
def create_session():

    return render_template(
        "applications/partygame/create_session.html",
        username=session.get("username"),
        role=session.get("role")
    )


# ==========================================
# SESSION DETAILS
# ==========================================

@partygame_bp.route("/partygame/session_detail/<int:session_id>")
@roles_required("superadmin", "host")
def session_detail(session_id):

    return render_template(
        "applications/partygame/session_detail.html",
        username=session.get("username"),
        role=session.get("role"),
        session_id=session_id
    )

# ==========================================
# MANAGE SESSIONS
# ==========================================
@partygame_bp.route("/partygame/manage_session")
@roles_required("superadin")
def manage_sessions():
    return render_template(
        "applications/manage_sessions.html", 
        username=session.get("username"),
        role=session.get("role")
    )

# ==========================================
# MANAGE GAMES
# ==========================================

@partygame_bp.route("/partygame/manage_games")
@roles_required("superadmin", "content_manager")
def manage_games():

    return render_template(
        "applications/partygame/manage_games.html",
        username=session.get("username"),
        role=session.get("role")
    )


# ==========================================
# MANAGE GAMES API
# SUPERADMIN / CONTENT MANAGER
# ==========================================

def create_game_slug(name):
    """Maak een URL-veilige slug op basis van de gamenaam."""

    normalized = unicodedata.normalize("NFKD", name)
    normalized = normalized.encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", normalized.lower())
    return slug.strip("-")


def get_game_categories(cursor, game_id):
    """Haal alle categorieën van één game op."""

    cursor.execute(
        """
        SELECT c.id, c.name, c.description
        FROM game_categories c
        INNER JOIN game_category_links l
            ON l.category_id = c.id
        WHERE l.game_id = %s
        ORDER BY c.name
        """,
        (game_id,)
    )

    return cursor.fetchall()


def validate_game_data(data):
    """Controleer de verplichte gamegegevens."""

    if not isinstance(data, dict):
        return None, "Ongeldige gegevens."

    name = str(data.get("name", "")).strip()
    description = str(data.get("description", "")).strip()
    rules = str(data.get("rules", "")).strip()
    image_path = str(data.get("image_path", "")).strip()
    engine = str(data.get("engine", "html")).strip().lower()

    try:
        min_players = int(data.get("min_players", 1))
        max_players = int(data.get("max_players", 10))
        duration_seconds = int(data.get("duration_seconds", 300))
    except (ValueError, TypeError):
        return None, "Spelers en speelduur moeten geldige getallen zijn."

    if not name or len(name) > 100:
        return None, "De naam is verplicht en mag maximaal 100 tekens bevatten."

    if not 1 <= min_players <= max_players <= 100:
        return None, "Het aantal spelers moet tussen 1 en 100 liggen."

    if not 1 <= duration_seconds <= 86400:
        return None, "De speelduur moet tussen 1 seconde en 24 uur liggen."

    if engine not in ("html", "flask"):
        return None, "Ongeldige game-engine."

    if len(image_path) > 255:
        return None, "Het afbeeldingspad is te lang."

    category_ids = data.get("category_ids", [])

    if not isinstance(category_ids, list):
        return None, "Ongeldige categorieën."

    try:
        category_ids = list(dict.fromkeys(int(category_id) for category_id in category_ids))
    except (ValueError, TypeError):
        return None, "Ongeldige categorie-ID."

    if any(category_id <= 0 for category_id in category_ids):
        return None, "Ongeldige categorie-ID."

    return {
        "name": name,
        "description": description,
        "rules": rules,
        "image_path": image_path or None,
        "engine": engine,
        "min_players": min_players,
        "max_players": max_players,
        "duration_seconds": duration_seconds,
        "category_ids": category_ids
    }, None


def save_game_categories(cursor, game_id, category_ids):
    """Vervang de categorieën die aan een game gekoppeld zijn."""

    if category_ids:
        placeholders = ", ".join(["%s"] * len(category_ids))

        cursor.execute(
            f"""
            SELECT id
            FROM game_categories
            WHERE id IN ({placeholders})
            """,
            tuple(category_ids)
        )

        existing_ids = {row["id"] for row in cursor.fetchall()}

        if existing_ids != set(category_ids):
            raise ValueError("Een of meerdere categorieën bestaan niet.")

    cursor.execute(
        "DELETE FROM game_category_links WHERE game_id = %s",
        (game_id,)
    )

    for category_id in category_ids:
        cursor.execute(
            """
            INSERT INTO game_category_links (game_id, category_id)
            VALUES (%s, %s)
            """,
            (game_id, category_id)
        )


# ------------------------------------------
# GET ALL GAMES
# ------------------------------------------

@partygame_bp.route("/partygame/api/games", methods=["GET"])
@roles_required("superadmin", "content_manager")
def api_get_games():

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        search = request.args.get("search", "").strip()
        status = request.args.get("status", "all")
        category_id = request.args.get("category", "all")

        query = """
            SELECT
                g.id,
                g.name,
                g.slug,
                g.description,
                g.engine,
                g.min_players,
                g.max_players,
                g.duration_seconds,
                g.rules,
                g.image_path,
                g.is_active,
                g.created_at,
                g.updated_at,
                COUNT(DISTINCT s.id) AS times_played,
                COALESCE(AVG(s.duration_seconds), 0) AS average_duration,
                COALESCE(SUM(s.player_count), 0) AS total_players
            FROM games g
            LEFT JOIN game_statistics s ON s.game_id = g.id
            WHERE 1 = 1
        """

        params = []

        if search:
            query += " AND (g.name LIKE %s OR g.description LIKE %s)"
            params.extend([f"%{search}%", f"%{search}%"])

        if status == "active":
            query += " AND g.is_active = 1"
        elif status == "inactive":
            query += " AND g.is_active = 0"

        if category_id != "all":
            try:
                category_id = int(category_id)
            except ValueError:
                return jsonify({"error": "Ongeldige categorie."}), 400

            query += """
                AND EXISTS (
                    SELECT 1
                    FROM game_category_links l
                    WHERE l.game_id = g.id
                    AND l.category_id = %s
                )
            """
            params.append(category_id)

        query += """
            GROUP BY g.id
            ORDER BY g.name ASC
        """

        cursor.execute(query, tuple(params))
        games = cursor.fetchall()

        for game in games:
            game["categories"] = get_game_categories(cursor, game["id"])
            game["average_duration"] = float(game["average_duration"])

            if game["created_at"]:
                game["created_at"] = game["created_at"].isoformat()

            if game["updated_at"]:
                game["updated_at"] = game["updated_at"].isoformat()

        return jsonify({"games": games})

    except mysql.connector.Error:
        current_app.logger.exception("Error retrieving PartyGame games")
        return jsonify({"error": "De games konden niet worden opgehaald."}), 503

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


# ------------------------------------------
# CREATE GAME
# ------------------------------------------

@partygame_bp.route("/partygame/api/games", methods=["POST"])
@roles_required("superadmin", "content_manager")
def api_create_game():

    data, error = validate_game_data(request.get_json(silent=True))

    if error:
        return jsonify({"error": error}), 400

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        slug = create_game_slug(data["name"])

        if not slug:
            return jsonify({"error": "De naam kan niet als slug worden gebruikt."}), 400

        cursor.execute(
            "SELECT id FROM games WHERE slug = %s",
            (slug,)
        )

        if cursor.fetchone():
            return jsonify({"error": "Er bestaat al een game met deze naam."}), 409

        cursor.execute(
            """
            INSERT INTO games (
                name, slug, description, engine,
                min_players, max_players, duration_seconds,
                rules, image_path, is_active
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, 1)
            """,
            (
                data["name"],
                slug,
                data["description"],
                data["engine"],
                data["min_players"],
                data["max_players"],
                data["duration_seconds"],
                data["rules"],
                data["image_path"]
            )
        )

        game_id = cursor.lastrowid

        save_game_categories(cursor, game_id, data["category_ids"])

        connection.commit()

        return jsonify({
            "message": "Game succesvol aangemaakt.",
            "game_id": game_id
        }), 201

    except ValueError as error:
        if connection:
            connection.rollback()
        return jsonify({"error": str(error)}), 400

    except mysql.connector.Error:
        if connection:
            connection.rollback()
        current_app.logger.exception("Error creating PartyGame game")
        return jsonify({"error": "De game kon niet worden aangemaakt."}), 503

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


# ------------------------------------------
# GET ONE GAME
# ------------------------------------------

@partygame_bp.route("/partygame/api/games/<int:game_id>", methods=["GET"])
@roles_required("superadmin", "content_manager")
def api_get_game(game_id):

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM games WHERE id = %s",
            (game_id,)
        )

        game = cursor.fetchone()

        if not game:
            return jsonify({"error": "Game niet gevonden."}), 404

        game["categories"] = get_game_categories(cursor, game_id)

        cursor.execute(
            """
            SELECT config_key, config_value
            FROM game_configurations
            WHERE game_id = %s
            """,
            (game_id,)
        )

        game["configurations"] = {
            row["config_key"]: row["config_value"]
            for row in cursor.fetchall()
        }

        for key in ("created_at", "updated_at"):
            if game[key]:
                game[key] = game[key].isoformat()

        return jsonify({"game": game})

    except mysql.connector.Error:
        current_app.logger.exception("Error retrieving PartyGame game")
        return jsonify({"error": "De game kon niet worden opgehaald."}), 503

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


# ------------------------------------------
# UPDATE GAME
# ------------------------------------------

@partygame_bp.route("/partygame/api/games/<int:game_id>", methods=["PUT"])
@roles_required("superadmin", "content_manager")
def api_update_game(game_id):

    data, error = validate_game_data(request.get_json(silent=True))

    if error:
        return jsonify({"error": error}), 400

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            "SELECT id FROM games WHERE id = %s",
            (game_id,)
        )

        if not cursor.fetchone():
            return jsonify({"error": "Game niet gevonden."}), 404

        slug = create_game_slug(data["name"])

        cursor.execute(
            "SELECT id FROM games WHERE slug = %s AND id != %s",
            (slug, game_id)
        )

        if cursor.fetchone():
            return jsonify({"error": "Er bestaat al een game met deze naam."}), 409

        cursor.execute(
            """
            UPDATE games
            SET
                name = %s,
                slug = %s,
                description = %s,
                engine = %s,
                min_players = %s,
                max_players = %s,
                duration_seconds = %s,
                rules = %s,
                image_path = %s
            WHERE id = %s
            """,
            (
                data["name"],
                slug,
                data["description"],
                data["engine"],
                data["min_players"],
                data["max_players"],
                data["duration_seconds"],
                data["rules"],
                data["image_path"],
                game_id
            )
        )

        save_game_categories(cursor, game_id, data["category_ids"])

        connection.commit()

        return jsonify({"message": "Game succesvol bijgewerkt."})

    except ValueError as error:
        if connection:
            connection.rollback()
        return jsonify({"error": str(error)}), 400

    except mysql.connector.Error:
        if connection:
            connection.rollback()
        current_app.logger.exception("Error updating PartyGame game")
        return jsonify({"error": "De game kon niet worden bijgewerkt."}), 503

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


# ------------------------------------------
# DELETE GAME
# ------------------------------------------

@partygame_bp.route("/partygame/api/games/<int:game_id>", methods=["DELETE"])
@roles_required("superadmin", "content_manager")
def api_delete_game(game_id):

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM games WHERE id = %s",
            (game_id,)
        )

        if cursor.rowcount == 0:
            return jsonify({"error": "Game niet gevonden."}), 404

        connection.commit()

        return jsonify({"message": "Game succesvol verwijderd."})

    except mysql.connector.IntegrityError:
        if connection:
            connection.rollback()
        return jsonify({
            "error": "Deze game heeft speelgeschiedenis en kan daarom niet worden verwijderd."
        }), 409

    except mysql.connector.Error:
        if connection:
            connection.rollback()
        current_app.logger.exception("Error deleting PartyGame game")
        return jsonify({"error": "De game kon niet worden verwijderd."}), 503

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


# ------------------------------------------
# ACTIVATE / DEACTIVATE GAME
# ------------------------------------------

@partygame_bp.route(
    "/partygame/api/games/<int:game_id>/status",
    methods=["PATCH"]
)
@roles_required("superadmin", "content_manager")
def api_update_game_status(game_id):

    data = request.get_json(silent=True) or {}
    is_active = data.get("is_active")

    if not isinstance(is_active, bool):
        return jsonify({"error": "Ongeldige status."}), 400

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            UPDATE games
            SET is_active = %s
            WHERE id = %s
            """,
            (is_active, game_id)
        )

        if cursor.rowcount == 0:
            cursor.execute(
                "SELECT id FROM games WHERE id = %s",
                (game_id,)
            )

            if not cursor.fetchone():
                return jsonify({"error": "Game niet gevonden."}), 404

        connection.commit()

        return jsonify({
            "message": "Game status bijgewerkt.",
            "is_active": is_active
        })

    except mysql.connector.Error:
        if connection:
            connection.rollback()
        current_app.logger.exception("Error updating PartyGame game status")
        return jsonify({"error": "De status kon niet worden aangepast."}), 503

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


# ------------------------------------------
# GET CATEGORIES
# ------------------------------------------

@partygame_bp.route("/partygame/api/categories", methods=["GET"])
@roles_required("superadmin", "content_manager")
def api_get_categories():

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT id, name, description
            FROM game_categories
            ORDER BY name ASC
            """
        )

        return jsonify({"categories": cursor.fetchall()})

    except mysql.connector.Error:
        current_app.logger.exception("Error retrieving PartyGame categories")
        return jsonify({"error": "Categorieën konden niet worden opgehaald."}), 503

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


# ==========================================
# MANAGE USERS
# SUPERADMIN ONLY
# ==========================================

@partygame_bp.route(
    "/partygame/manage_users",
    methods=["GET", "POST"]
)
@roles_required("superadmin")
def manage_users():

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        # CREATE USER
        if request.method == "POST":

            voornaam = request.form.get("voornaam", "").strip()
            achternaam = request.form.get("achternaam", "").strip()
            email = request.form.get("email", "").strip().lower()
            password = request.form.get("password", "")
            password_confirm = request.form.get("password_confirm", "")
            role = request.form.get("role", "").strip()

            if not all([voornaam, achternaam, email, password, password_confirm, role]):
                flash("Vul alle velden in.", "error")

            elif "@" not in email or "." not in email.split("@")[-1]:
                flash("Geef een geldig e-mailadres in.", "error")

            elif len(password) < 12:
                flash("Het wachtwoord moet minimaal 12 tekens bevatten.", "error")

            elif password != password_confirm:
                flash("De wachtwoorden komen niet overeen.", "error")

            elif role not in ALLOWED_ROLES:
                flash("Ongeldige gebruikersrol.", "error")

            else:
                password_hash = password_hasher.hash(password)

                try:
                    cursor.execute(
                        """
                        INSERT INTO users
                            (voornaam, achternaam, email, wachtwoord, rol, actief)
                        VALUES
                            (%s, %s, %s, %s, %s, 1)
                        """,
                        (
                            voornaam,
                            achternaam,
                            email,
                            password_hash,
                            role
                        )
                    )

                    connection.commit()

                    flash(
                        f"Account voor {voornaam} {achternaam} succesvol aangemaakt.",
                        "success"
                    )

                    return redirect(url_for("partygame.manage_users"))

                except mysql.connector.IntegrityError as error:
                    connection.rollback()

                    if error.errno == 1062:
                        flash("Dit e-mailadres is al in gebruik.", "error")
                    else:
                        raise

        # READ USERS
        cursor.execute("""
            SELECT
                id,
                voornaam,
                achternaam,
                email,
                rol,
                actief,
                aangemaakt_op
            FROM users
            ORDER BY id ASC
        """)

        users = cursor.fetchall()

        return render_template(
            "applications/partygame/manage_users.html",
            username=session.get("username"),
            role=session.get("role"),
            users=users
        )

    except mysql.connector.Error:
        current_app.logger.exception(
            "Database error in PartyGame manage_users"
        )
        abort(503)

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# ==========================================
# SETTINGS
# SUPERADMIN ONLY
# ==========================================

@partygame_bp.route("/partygame/settings")
@roles_required("superadmin")
def settings():

    return render_template(
        "applications/partygame/settings.html",
        username=session.get("username"),
        role=session.get("role")
    )

# ==========================================
# Routes files
# ==========================================

@partygame_bp.route("/partygame/footer")
def footer():
    return render_template("applications/partygame/includes/footer.html")