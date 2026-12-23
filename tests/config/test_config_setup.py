import pytest
from flask.config import Config

from app.config import load_config
from tests.config.env_values import TEST_ONLY_KEY_PREFIX, prod_vars, test_exclusive_vars


@pytest.mark.parametrize("exc_k", prod_vars.keys())
def test_prod_config_validation(prod_env, exc_k):
    config = Config(root_path=".")
    load_config(config)  # all env vars set, should not raise

    prod_env.delenv(exc_k)
    with pytest.raises(ValueError, match=exc_k):
        load_config(config)


@pytest.mark.parametrize("exc_k", test_exclusive_vars.keys())
def test_test_config_validation(test_env, exc_k):
    config = Config(root_path=".")
    load_config(config)  # all env vars set, should not raise
    test_env.delenv(exc_k)
    with pytest.raises(ValueError, match=exc_k):
        load_config(config)


@pytest.mark.parametrize("exc_k", test_exclusive_vars.keys())
def test_test_config_blocks_fall_through(test_env, exc_k):
    config = Config(root_path=".")
    load_config(config)
    test_env.delenv(exc_k)
    test_env.setenv(exc_k.removeprefix(TEST_ONLY_KEY_PREFIX), "non_test_profile_val")
    with pytest.raises(ValueError, match=exc_k):
        load_config(config)
