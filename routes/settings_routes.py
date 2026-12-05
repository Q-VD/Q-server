
from flask import Blueprint, render_template

settings_bp = Blueprint("settings", __name__)


@settings_bp.route("/instellingen")
def instellingen():
    return render_template("personal/instellingen.html")


@settings_bp.route("/profile")
def profile():
    return render_template("personal/instellingen/profile.html")


@settings_bp.route("/password")
def password():
    return render_template("personal/instellingen/wachtwoord.html")


@settings_bp.route("/theme")
def theme():
    return render_template("personal/instellingen/thema.html")


@settings_bp.route("/preferences")
def preferences():
    return render_template("personal/instellingen/voorkeuren.html")


@settings_bp.route("/data-management")
def data_management():
    return render_template("personal/instellingen/gegevensbeheer.html")
