
from flask import Blueprint, render_template

hobby_bp = Blueprint("hobby", __name__)


@hobby_bp.route("/hobby")
def hobby():
    return render_template("personal/hobby.html")

@hobby_bp.route("/hobby/overview")
def hobby_overview():
    return render_template("personal/hobby/overview.html")

@hobby_bp.route("/hobby/activities")
def hobby_activities():
    return render_template("personal/hobby/activities.html")

@hobby_bp.route("/hobby/goals")
def hobby_goals():
    return render_template("personal/hobby/goals.html")

@hobby_bp.route("/hobby/report")
def hobby_report():
    return render_template("personal/hobby/report.html")