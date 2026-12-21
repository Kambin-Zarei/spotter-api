from datetime import UTC, datetime, timedelta

from app.models import Event
from tests.events.utils import serialize


def test_list_time_filtering(db_session, client):
    ongoing = Event(
        name="Test",
        location="Test",
        geo="POINT(-5 5)",
        starts_at=datetime.now(UTC),
        ends_at=datetime.now(UTC) + timedelta(hours=2),
    )
    just_ended = Event(
        name="Test",
        location="Test",
        geo="POINT(-5 5)",
        starts_at=datetime.now(UTC) - timedelta(hours=2),
        ends_at=datetime.now(UTC),
    )
    db_session.add(ongoing)
    db_session.add(just_ended)
    db_session.commit()

    res = client.get("/api/v1/events")
    assert res.status_code == 200
    assert isinstance(res.json, list)
    assert len(res.json) == 1

    queried = res.json[0]
    assert queried == serialize(ongoing)
