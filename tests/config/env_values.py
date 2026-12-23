env_vars = {
    "PGHOST": "host",
    "PGPORT": "port",
    "SECRET_KEY": "secret_key",
    "JWT_SECRET_KEY": "jwt_secret_key",
}

prod_exclusive_vars = {
    "PGUSER": "user",
    "PGPASSWORD": "pass",
    "PGDATABASE": "db",
}
prod_vars = env_vars | prod_exclusive_vars

TEST_ONLY_KEY_PREFIX = "TEST_"

test_exclusive_vars = {
    "TEST_PGUSER": "test_user",
    "TEST_PGDATABASE": "test_db",
}
test_vars = (
    env_vars
    | test_exclusive_vars
    | {
        "TEST_PGPASSWORD": "test_pass",
    }
)
