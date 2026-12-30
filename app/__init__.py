from flask import Flask
from sqlalchemy.engine import URL
from werkzeug.exceptions import HTTPException

from app.config import load_config
from app.errors import handle_exception, handle_http_exception
from app.extensions import cors, db, ma, migrate


def create_app(cfg_overrides=None):

    app = Flask(__name__, instance_relative_config=True)
    load_config(app.config, cfg_overrides)

    app.config["SQLALCHEMY_DATABASE_URI"] = URL.create(
        drivername="postgresql",
        username=app.config.get("PGUSER"),
        password=app.config.get("PGPASSWORD"),
        host=app.config.get("PGHOST"),
        port=app.config.get("PGPORT"),
        database=app.config.get("PGDATABASE"),
    )
    db.init_app(app)
    ma.init_app(app)
    migrate.init_app(app, db)
    cors.init_app(app)
    with app.app_context():
        app.register_error_handler(HTTPException, handle_http_exception)
        app.register_error_handler(Exception, handle_exception)
        from .routes_v1 import api_v1_bp

        app.register_blueprint(api_v1_bp)

    return app
