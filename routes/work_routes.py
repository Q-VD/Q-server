
from flask import Blueprint, render_template

work_bp = Blueprint("work", __name__)

@work_bp.route("/cv")
def cv():
    return render_template("work/cv.html")


@work_bp.route("/vaardigheden")
def vaardigheden():
    return render_template("work/vaardigheden.html")


@work_bp.route("/projecten")
def projecten():
    return render_template("work/projecten.html")
