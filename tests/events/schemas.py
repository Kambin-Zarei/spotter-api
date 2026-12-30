from app.extensions import ma
from app.routes_v1.events.schemas import EventSchema


class ResponseSchema(EventSchema):
    id = ma.auto_field(required=True, dump_only=False)
