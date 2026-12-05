
from flask import Blueprint, render_template

personal_bp = Blueprint("personal", __name__)

@personal_bp.route("/start")
def start():
    return render_template("start.html")


@personal_bp.route("/agenda")
def agenda():
    return render_template("personal/agenda.html")


@personal_bp.route("/takenlijst")
def takenlijst():
    return render_template("personal/takenlijst.html")


@personal_bp.route("/doelen")
def doelen():
    return render_template("personal/doelen.html")


@personal_bp.route("/notitie")
def notitie():
    return render_template("personal/notitie.html")


@personal_bp.route("/hobby")
def hobby():
    return render_template("personal/hobby.html")


@personal_bp.route("/finances")
def finances():
    return render_template("personal/finances.html")
