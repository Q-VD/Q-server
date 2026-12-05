
from flask import Blueprint, render_template

partygame_bp = Blueprint("partygame", __name__)

# ==========================================
# PUBLIC ROUTES
# ==========================================

@partygame_bp.route("/partygame/join")
def join():
    return render_template("applications/partygame/join.html")

# ==========================================
# ADMIN / HOST ROUTES
# ==========================================

@partygame_bp.route("/partygame/dashboard")
def dashboard():
    return render_template(
        "applications/partygame/dashboard.html",
        username="Administrator",
        role="superadmin",
        active_players=0,
        active_sessions=0,
        available_games=0,
        sessions=[]
    )
    
@partygame_bp.route("/partygame/create_session")
def create_session():
    return render_template(
        "applications/partygame/create_session.html",
        username="Administrator",
        role="superadmin"
    )

@partygame_bp.route("/partygame/session_detail")
def session_detail():
    return render_template(
        "applications/partygame/session_detail.html",
        username="Administrator",
        role="superadmin"
    )

@partygame_bp.route("/partygame/manage_games")
def manage_games():
    return render_template(
        "applications/partygame/manage_games.html",
        username="Administrator",
        role="superadmin"
    )

@partygame_bp.route("/partygame/manage_users")
def manage_users():
    return render_template(
        "applications/partygame/manage_users.html",
        username="Administrator",
        role="superadmin"
    )
    
@partygame_bp.route("/partygame/settings")
def settings():
    return render_template(
        "applications/partygame/settings.html",
        username="Administrator",
        role="superadmin"
    )

@partygame_bp.route("/partygame/logout")
def logout():
    # back to login page ( templates/applications/partygame/index.html )
    return render_template("applications/partygame/index.html")