from datetime import UTC, datetime, timedelta

from app.models import Event


def test_valid_id(client, db_session, seed_single):
    res = client.get(f"/api/v1/events/{seed_single.id}")
    assert res.status_code == 200
    assert res.json["name"] == seed_single.name
    assert res.json["location"] == seed_single.location
    assert res.json["name"] == seed_single.name
    assert datetime.fromisoformat(res.json["starts_at"]) == seed_single.starts_at
    assert datetime.fromisoformat(res.json["ends_at"]) == seed_single.ends_at


def test_invalid_id(client, db_session, seed_single):
    res = client.get(f"/api/v1/events/{seed_single.id + 1}")
    assert res.status_code == 404
