# Project: Q-Server
# date last modified: 03 - 12 - 2026
# Author: Quinten van Dommelen
# Version 1.0

# COMMANDS:
# Flask herstarten commando: sudo systemctl restart website

from flask import Flask, request, render_template, send_from_directory
from pathlib import Path
from math import sqrt, isfinite # isfinite: controleert of een getal eindig is

BASE_DIR = Path(__file__).resolve().parent

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates")
)


# ==========================================
# BESTANDEN
# ==========================================

@app.route("/<path:filename>")
def template_files(filename):
    return send_from_directory(BASE_DIR, filename)


# ==========================================
# PAGINA'S
# ==========================================

# ALGEMEEN DASHBOARD
@app.route("/")
def home():
    return render_template("flask.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

# PERSOONLIJK DASHBOARD
@app.route("/Pdash")
def persoonlijk_dashboard():
    return render_template("Pdash.html")

@app.route("/start")
def start():
    return render_template("start.html")

@app.route("/agenda")
def agenda():
    return render_template("personal/agenda.html")

@app.route("/takenlijst")
def takenlijst():
    return render_template("personal/takenlijst.html")

@app.route("/doelen")
def doelen():
    return render_template("personal/doelen.html")

@app.route("/notitie")
def notitie():
    return render_template("personal/notitie.html")

@app.route("/hobby")
def hobby():
    return render_template("personal/hobby.html")

@app.route("/financiën")
def financiën():
    return render_template("personal/financiën.html")

@app.route("/instellingen")
def instellingen():
    return render_template("personal/instellingen.html")

# instellingen subpagina's
@app.route("/profile")
def profile():
    return render_template("personal/instellingen/profile.html")

@app.route("/password")
def password():
    return render_template("personal/instellingen/wachtwoord.html")

@app.route("/theme")
def theme():
    return render_template("personal/instellingen/thema.html")

@app.route("/preferences")
def preferences():
    return render_template("personal/instellingen/voorkeuren.html")

@app.route("/data-management")
def data_management():
    return render_template("personal/instellingen/gegevensbeheer.html")

# WERK DASHBOARD
@app.route("/Wdash")
def werk_dashboard():
    return render_template("Wdash.html")

@app.route("/cv")
def cv():
    return render_template("work/cv.html")

@app.route("/vaardigheden")
def vaardigheden():
    return render_template("work/vaardigheden.html")

@app.route("/projecten")
def projecten():
    return render_template("work/projecten.html")

# APPLICATIE DASHBOARD
@app.route("/Adash")
def applicatie_dashboard():
    return render_template("Adash.html")


# ==========================================
# LOKALE TEST
# ==========================================

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )