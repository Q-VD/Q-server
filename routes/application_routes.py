
from flask import Blueprint, render_template

application_bp = Blueprint("application", __name__)

@application_bp.route("/Quiz")
def quiz():
    return render_template("application/Quiz1/quiz.html")