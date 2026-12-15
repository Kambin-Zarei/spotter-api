# Spotter - API
- Flask + SQLAlchemy backend

## Setup (Development):
- NOTE: Before spinning up the server:
    - Set up the PostgreSQL dev database:
        - MacOS/Linux:
            1. Install and setup `postgresql`
            2. Open `psql` as superuser
            3. Create the dev database owner (PGUSER):
                - Ex: `CREATE ROLE spotter_dev LOGIN PASSWORD 'spotter_dev_password';`
            4. Create the dev database (PGDATABASE):
                - Ex: `CREATE DATABASE spotter_dev OWNER spotter_dev;`
            5. Supply Postgres password to Flask with either:
                - New `~/.pgpass`, permissions set with `chmod 600 ~/.pgpass`, including a password-file entry for the newly created user and database
                    - Entry is in the format `{host}:{port}:{database_name}:{user}:{pass}`
                    - Ex: `localhost:5432:spotter_dev:spotter_dev:spotter_dev_password`
                - Setting `PGPASSWORD` in the Git-ignored `instance/config.py`
                    - Ex: `PGPASSWORD="spotter_dev_password"`

    - Supply the following in `instance/config.py`:
        - `PGDATABASE`: name of the dev database
        - `PGUSER`: username of dev database's owner
    - Set `PROFILE` env var to 'dev' by doing either of the following:
        - Executing `export PROFILE="dev"` in the terminal (scoped to a session)
        - Writing `PROFILE="dev"` in `api/.env` (persistent across sessions)

1. From `api/`:
    1. Create new virtual environment with `python -m venv .venv`
    2. Activate virtual environment with `source .venv/bin/activate`
    3. Install dependencies with `pip install -r requirements.txt`
    4. Spin up the server with `flask run`
3. In a separate terminal session, execute `curl 127.0.0.1:5000/api/v1/health`; confirm { "status": "ok" } response

## Testing
### TODO:
