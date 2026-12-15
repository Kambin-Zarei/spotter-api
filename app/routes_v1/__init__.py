from flask import Blueprint

v1_bp = Blueprint("v1", __name__, url_prefix="/api/v1")

from app.routes_v1 import health
