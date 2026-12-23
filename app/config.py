import os
from datetime import timedelta

SECRET_KEY_FALLBACK = "dev-fallback-secret-key-change-in-prod"


def load_config(app_cfg, overrides=None):
    profile = os.environ.get("PROFILE")

    match profile:
        case "dev":
            app_cfg.from_object(DevConfig())
        case "prod":
            app_cfg.from_object(ProdConfig())
            for required in [
                "PGUSER",
                "PGPASSWORD",
                "PGDATABASE",
                "PGHOST",
                "PGPORT",
                "SECRET_KEY",
                "JWT_SECRET_KEY",
            ]:
                set_val = app_cfg.get(required)
                if not set_val or not set_val.strip():
                    raise ValueError(f"{required} must be set in production")
        case "test":
            app_cfg.from_object(TestConfig())
            app_cfg.from_mapping(overrides)
            if not app_cfg.get("PGUSER") or not app_cfg.get("PGUSER").strip():
                raise ValueError(
                    "TEST_PGUSER env var must be supplied for test profile"
                )
            elif not app_cfg.get("PGDATABASE") or not app_cfg.get("PGDATABASE").strip():
                raise ValueError(
                    "TEST_PGDATABASE env var must be supplied for test profile"
                )
        case _:
            raise ValueError("PROFILE env var must be set to 'dev', 'prod', or 'test'")


class Config:
    @property
    def SQLALCHEMY_ENGINE_OPTIONS(self):
        return {
            "pool_pre_ping": True,
            "pool_recycle": 300,
        }

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    @property
    def CORS_ORIGINS(self):
        return tuple(os.environ.get("CORS_ORIGINS", "http://localhost:3000").split(","))

    JWT_ACCESS_TOKEN_EXPIRES = timedelta(minutes=30)
    JWT_REFRESH_TOKEN_EXPIRES = timedelta(days=7)
    TESTING = False

    @property
    def PGUSER(self):
        return os.environ.get("PGUSER")

    @property
    def PGPASSWORD(self):
        return os.environ.get("PGPASSWORD")

    @property
    def PGDATABASE(self):
        return os.environ.get("PGDATABASE")


class DevConfig(Config):
    @property
    def SECRET_KEY(self):
        return os.environ.get("SECRET_KEY", SECRET_KEY_FALLBACK)

    @property
    def JWT_SECRET_KEY(self):
        return os.environ.get("JWT_SECRET_KEY", SECRET_KEY_FALLBACK)


class ProdConfig(Config):
    @property
    def PGHOST(self):
        return os.environ.get("PGHOST")

    @property
    def PGPORT(self):
        return os.environ.get("PGPORT")

    @property
    def SECRET_KEY(self):
        return os.environ.get("SECRET_KEY")

    @property
    def JWT_SECRET_KEY(self):
        return os.environ.get("JWT_SECRET_KEY")


class TestConfig(Config):
    @property
    def PGUSER(self):
        return os.environ.get("TEST_PGUSER")

    @property
    def PGPASSWORD(self):
        return os.environ.get("TEST_PGPASSWORD")

    @property
    def PGDATABASE(self):
        return os.environ.get("TEST_PGDATABASE")

    SECRET_KEY = "this-is-the-dummy-test-secret-key-at-least-32-chars"
    JWT_SECRET_KEY = "this-is-the-dummy-test-jwt-secret-key-at-least-32-chars"
    TESTING = True
