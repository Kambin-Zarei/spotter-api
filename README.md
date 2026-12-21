# Spotter - API
- Flask + SQLAlchemy backend

## Versions:
- Python >= 3.10 (developed and tested on 3.14.11)
- PostgreSQL >= 16 (tested on 18.7)

## Setup (Development):
- **NOTE**: Instructions assume user is running Linux/MacOS
### Prerequisites:
- Install and setup `postgresql` and `PostGIS`
- [**OPTIONAL**]: for macOS (homebrew) users, create default psql superuser:
    ```bash
    createuser -s postgres
    ```
### Database Setup
- Set up development database (replace placeholders with actual values):
    ```bash
    psql -U postgres
    CREATE ROLE <dev_db_owner_name> LOGIN PASSWORD '<dev_db_owner_pass>';
    CREATE DATABASE <dev_db_name> OWNER <dev_db_owner_name>;
    \c <dev_db_name>
    CREATE EXTENSION PostGIS;
    \q
    ```

### Environment Configuration
1. Change directories to `<base_path>/api`
2. Supply development database owner's password with either:
    - Postgres password file (`*` wildcards correspond to host and port respectively):
        ```bash
        echo -e '*:*:<dev_db_name>:<dev_db_owner_name>:<dev_db_owner_pass>\n' >> ~/.pgpass
        chmod 600 ~/.pgpass
        ```
    - Environment variable file (git-ignored) at `api/.env`:
        ```bash
        echo -e 'PGPASSWORD="<dev_db_owner_pass>"\n' >> .env
        ```

3. Supply the database and owner names in `api/.env`:
    ```bash
    echo -e 'PGDATABASE="<dev_db_name>"\nPGUSER="<dev_db_owner_name>"\n' >> .env
    ```
4. Set profile to `dev` with either:
    - Terminal session-scoped environment variable: `export PROFILE="dev"`
    - Persistent environment variable file at `api/.env`: `echo 'PROFILE="dev"' >> .env`

5. Set Flask dev server port number:
    ```bash
    echo -e 'FLASK_RUN_PORT=<PORT>\n' >> .env
    ```

### Running the Server
1. From `api/`, execute the following:
    ```bash
    python -m venv .venv                # create new virtual environment
    source .venv/bin/activate           # activate virtual environment
    pip install -r requirements.txt     # install dependencies
    flask db upgrade                    # run db migrations
    flask run                           # spin up server
    ```
2. In a separate terminal session, execute `curl localhost:<FLASK_RUN_PORT>/api/v1/health`, replacing `FLASK_RUN_PORT` with the value assigned to it in `api/.env`; confirm { "status": "ok" } response

## Testing
### Prerequisites
- Set up the development environment (repeat **Setup (Development)**)
### Database Setup
- Set up test database by repeating **Database Setup** under **Setup (Development)** with test-specific values
### Environment Configuration
- Repeat steps 2 and 3 of **Environment Configuration** under **Setup (Development)**; prepend all specified environment variable file fields with the `TEST_` prefix
### Running the Test Suite
- From `api/`, activate virtual environment and run test suite:
    ```bash
    source .venv/bin/activate
    python -m pytest
    ```
