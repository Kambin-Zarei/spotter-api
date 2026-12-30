from datetime import UTC, datetime, timedelta

import pytest

from app.models import Event
from app.routes_v1.events.schemas import EventSchema


@pytest.fixture()
def seed_single(db_session):
    event = Event(
        name="Test",
        location="Test",
        geo="POINT(5 -5)",
        starts_at=datetime.now(UTC) + timedelta(hours=2),
        ends_at=datetime.now(UTC) + timedelta(hours=2, minutes=15),
    )
    db_session.add(event)
    db_session.commit()
    return EventSchema().dump(event)


@pytest.fixture()
def seed_multi(db_session):
    now = datetime.now(UTC)

    # The first seed is the only event within 5,000m of the test's first search center
    events = [
        Event(
            name="Career Fair",
            location="3959 Fifth Ave, Pittsburgh, PA 15260",
            geo="POINT(-79.955775 40.443233)",
            starts_at=now + timedelta(weeks=1, hours=2),
            ends_at=now + timedelta(weeks=1, hours=4),
        ),
        Event(
            name="Game Night",
            description="Bring your friends for a night of board game extravaganza!",
            location="4200 Fifth Ave Room 304, Pittsburgh, PA 15260",
            geo="POINT(-79.9532 40.4443)",
            starts_at=now + timedelta(hours=2),
            ends_at=now + timedelta(hours=4),
        ),
        Event(
            name="CS Club General Meeting",
            description="Presentation, free pizza, and resume reviews with professionals from the industry. No sign up required!",
            location="School of Computing and Information, University of Pittsburgh, 135 N Bellefield Ave, Pittsburgh, PA 15260",
            geo="POINT(-79.952712 40.447332)",
            starts_at=now + timedelta(weeks=2, hours=2),
            ends_at=now + timedelta(weeks=2, hours=4),
        ),
    ]

    db_session.add_all(events)
    db_session.commit()
    events = sorted(events, key=lambda e: e.starts_at)
    return {dumped["name"]: dumped for dumped in EventSchema(many=True).dump(events)}
