
from flask import Blueprint, render_template

finance_bp = Blueprint("finance", __name__)

@finance_bp.route("/Foverview")
def finance_overview():
    return render_template("personal/financiën/overview.html")

@finance_bp.route("/Ftransactions")
def finance_transactions():
    return render_template("personal/financiën/transactions.html")

@finance_bp.route("/budget")
def finance_budget():
    return render_template("personal/financiën/budget.html")

@finance_bp.route("/Freport")
def finance_report():
    return render_template("personal/financiën/report.html")