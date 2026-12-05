
from flask import Blueprint, render_template

application_bp = Blueprint("application", __name__)

@application_bp.route("/quiz")
def quiz():
    return render_template("applications/quiz1/quiz.html")