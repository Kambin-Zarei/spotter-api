from dotenv import load_dotenv
from flask import Flask
from sqlalchemy.engine import URL

load_dotenv()

import app.models
from app.config import load_config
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
        from .routes_v1 import api_v1_bp

        app.register_blueprint(api_v1_bp)

    return app
