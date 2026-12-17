from app.extensions import ma
from app.models import Event


class EventSchema(ma.SQLAlchemySchema):
    class Meta:
        model = Event

    name = ma.auto_field()
    description = ma.auto_field()
    location = ma.auto_field()
    starts_at = ma.auto_field()
    ends_at = ma.auto_field()
