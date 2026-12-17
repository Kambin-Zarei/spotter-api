from datetime import datetime

from flask import abort, jsonify

from app.extensions import db
from app.models import Event
from app.routes_v1.events import events_bp
from app.routes_v1.events.schemas import EventSchema

event_schema = EventSchema()
events_schema = EventSchema(many=True)


@events_bp.route("", methods=["GET"])
def get_all():
    events = db.session.execute(
        db.select(Event)
        .order_by(Event.starts_at)
        .where(Event.ends_at >= datetime.now())
    ).scalars()
    return jsonify(events_schema.dump(events.all())), 200


@events_bp.route("/<int:event_id>", methods=["GET"])
def get(event_id):
    event = db.session.execute(
        db.select(Event).filter_by(id=event_id)
    ).scalar_one_or_none()
    if not event:
        return abort(404)
    return jsonify(event_schema.dump(event)), 200
