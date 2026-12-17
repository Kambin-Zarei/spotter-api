from flask import jsonify

from app.routes_v1 import api_v1_bp


@api_v1_bp.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200
