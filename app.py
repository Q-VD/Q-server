# Project: Q-Server
# date last modified: 03 - 12 - 2026
# Author: Quinten van Dommelen
# Version 2.2

# COMMANDS:
# Flask herstarten commando: sudo systemctl restart website

import os
from flask_wtf.csrf import CSRFProtect

from flask import Flask
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates")
)

app = Flask(__name__, template_folder=str(BASE_DIR / "templates"))

app.secret_key = os.environ.get("FLASK_SECRET_KEY")

csrf = CSRFProtect(app)

# ==========================================
# ROUTES IMPORTEREN
# ==========================================

from routes.file_routes import file_bp
from routes.main_routes import main_bp
from routes.personal_routes import personal_bp
from routes.settings_routes import settings_bp
from routes.work_routes import work_bp
from routes.application_routes import application_bp
from routes.finance_routes import finance_bp
from routes.hobby_routes import hobby_bp
from routes.partygame_routes import partygame_bp

# ==========================================
# ROUTES REGISTREREN
# ==========================================

app.register_blueprint(file_bp)
app.register_blueprint(main_bp)
app.register_blueprint(personal_bp)
app.register_blueprint(settings_bp)
app.register_blueprint(work_bp)
app.register_blueprint(application_bp)
app.register_blueprint(finance_bp)
app.register_blueprint(hobby_bp)
app.register_blueprint(partygame_bp)

# ==========================================
# APP RUNNEN
# ==========================================

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
