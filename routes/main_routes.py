
from flask import Blueprint, render_template

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def home():
    return render_template("flask.html")


@main_bp.route("/login")
def login():
    return render_template("login.html")


@main_bp.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@main_bp.route("/Pdash")
def persoonlijk_dashboard():
    return render_template("Pdash.html")

@main_bp.route("/Wdash")
def werk_dashboard():
    return render_template("Wdash.html")

@main_bp.route("/Adash")
def applicatie_dashboard():
    return render_template("Adash.html")

@main_bp.route("/Quinten")
def quinten():
    return render_template("Quinten.html")

@main_bp.route("/familie")
def familie():
    return render_template("familie.html")