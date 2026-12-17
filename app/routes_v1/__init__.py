from flask import Blueprint

api_v1_bp = Blueprint("api_v1", __name__, url_prefix="/api/v1")

from app.routes_v1 import health
from app.routes_v1.events import events_bp

api_v1_bp.register_blueprint(events_bp)
