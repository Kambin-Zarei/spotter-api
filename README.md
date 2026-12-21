# Spotter - API
- Flask + SQLAlchemy backend

## Setup (Development):
- NOTE: Instructions assume user is running Linux/MacOS
- Spinning up the server requires setting up the PostgreSQL dev database first:
    1. Install and setup `postgresql`
    2. Open the command line
    3. Create the dev database owner (PGUSER):
        - Ex: psql -c `CREATE ROLE spotter_dev LOGIN PASSWORD 'spotter_dev_pass`
    4. Create the dev database (PGDATABASE):
        - Ex: psql -c `CREATE DATABASE spotter_dev OWNER spotter_dev;`
    5. Enable PostGIS in the dev database:
        - Ex: `CREATE EXTENSION PostGIS;`
    6. Supply Postgres password to Flask with either:
        - New `~/.pgpass`, permissions set with `chmod 600 ~/.pgpass`, including a password-file entry for the newly created user and database
            - Entry is in the format `{host}:{port}:{database_name}:{user}:{pass}`
            - Ex: `localhost:5432:spotter_dev:spotter_dev:spotter_dev_password`
        - Setting `PGPASSWORD` in the Git-ignored `.env` file
            - Ex: `PGPASSWORD="spotter_dev_pass"`

    7. Supply the following in `api/.env`:
        - `PGDATABASE`: name of the dev database
        - `PGUSER`: username of dev database's owner
    8. Set `PROFILE` env var to 'dev' by doing either of the following:
        - Executing `export PROFILE="dev"` in the terminal (scoped to a session)
        - Writing `PROFILE="dev"` in `api/.env` (persistent across sessions)

1. From `api/`:
    1. Create new virtual environment with `python -m venv .venv`
    2. Activate virtual environment with `source .venv/bin/activate`
    3. Install dependencies with `pip install -r requirements.txt`
    4. Run migrations with `flask db upgrade`
    5. Spin up the server with `flask run`
3. In a separate terminal session, execute `curl 127.0.0.1:5000/api/v1/health`; confirm { "status": "ok" } response

## Testing
### TODO:
