import pytest
from env_values import prod_vars, test_vars


@pytest.fixture()
def prod_env(monkeypatch):
    monkeypatch.setenv("PROFILE", "prod")
    for k, v in prod_vars.items():
        monkeypatch.setenv(k, v)
    return monkeypatch


@pytest.fixture()
def test_env(monkeypatch):
    monkeypatch.setenv("PROFILE", "test")
    for k, v in test_vars.items():
        monkeypatch.setenv(k, v)
    return monkeypatch
