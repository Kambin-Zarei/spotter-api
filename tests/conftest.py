import os

import pytest
from dotenv import dotenv_values, find_dotenv
from flask_migrate import downgrade, upgrade
from sqlalchemy.orm import scoped_session, sessionmaker

from app import create_app
from app.extensions import db as _db


@pytest.fixture(scope="session")
def app():
    with pytest.MonkeyPatch.context() as mp:
        mp.setenv("PROFILE", "test")
        env = dotenv_values(find_dotenv())
        for key in ["TEST_PGUSER", "TEST_PGPASSWORD", "TEST_PGDATABASE"]:
            mp.setenv(key, os.environ.get(key, env.get(key, "")))
        app = create_app()

        with app.app_context():
            upgrade()
            yield app
            _db.session.remove()
            downgrade(revision="base")


@pytest.fixture(scope="function")
def db_session(app):
    with app.app_context():
        # New connection, outer transaction
        connection = _db.engine.connect()
        transaction = connection.begin()

        # New session bound to new connection
        session_factory = sessionmaker(
            bind=connection,
            join_transaction_mode="create_savepoint",
        )
        session = scoped_session(session_factory)

        old_session = _db.session
        _db.session = session

        yield session

        # Remove new session, rollback outer transaction, restore original session
        session.remove()
        transaction.rollback()
        connection.close()
        _db.session = old_session


@pytest.fixture()
def client(app):
    return app.test_client()


@pytest.fixture()
def runner(app):
    return app.test_cli_runner()
