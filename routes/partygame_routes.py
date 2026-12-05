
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
    return render_template("applications/partygame/dashboard.html")