
from flask import Blueprint, send_from_directory
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

file_bp = Blueprint("files", __name__)


@file_bp.route("/<path:filename>")
def template_files(filename):
    return send_from_directory(BASE_DIR, filename)
