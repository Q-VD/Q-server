
from dotenv import load_dotenv

from functools import wraps
import os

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
    current_app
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