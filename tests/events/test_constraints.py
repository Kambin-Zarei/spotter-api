from datetime import UTC, datetime, timedelta

import pytest
from sqlalchemy.exc import IntegrityError

from app.extensions import db
from app.models import Event


def test_invalid_times_insert(db_session, client):
    start = datetime.now(UTC) + timedelta(hours=4)
    end = start + timedelta(hours=2)

    inverted_times = Event(
        name="Test",
        location="Test",
        geo="POINT(-5 5)",
        starts_at=end,
        ends_at=start,
    )

    with (
        pytest.raises(IntegrityError, match="ck_events_starts_before_end"),
        db_session.begin_nested(),
    ):
        db_session.add(inverted_times)

    ends_at_start = Event(
        name="Test",
        location="Test",
        geo="POINT(-5 5)",
        starts_at=start,
        ends_at=start,
    )

    with (
        pytest.raises(IntegrityError, match="ck_events_starts_before_end"),
        db_session.begin_nested(),
    ):
        db_session.add(ends_at_start)
        db_session.flush()
