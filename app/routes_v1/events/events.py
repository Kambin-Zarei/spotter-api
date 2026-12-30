from datetime import UTC, datetime
from math import isfinite

from flask import jsonify, request
from geoalchemy2 import WKTElement
from geoalchemy2.functions import ST_DWithin

from app.extensions import db
from app.models import Event
from app.routes_v1.events import events_bp
from app.routes_v1.events.schemas import EventSchema

event_schema = EventSchema()
events_schema = EventSchema(many=True)


@events_bp.route("", methods=["GET"])
def get_all():
    bounds = {
        "lon": [-180, 180],
        "lat": [-90, 90],
        "radius_m": [0, 5000],
    }

    params = {}
    missing = 0
    for k in bounds:
        params[k] = request.args.get(k)
        if not params[k]:
            missing += 1

    center = None
    query = (
        db.select(Event)
        .order_by(Event.starts_at)
        .where(Event.ends_at > datetime.now(UTC))
    )
    if missing == 0:
        for k, v in params.items():
            try:
                params[k] = float(v)
            except (ValueError, TypeError):
                return jsonify({"error": f"{k} must be a number"}), 400
            else:
                if (
                    not isfinite(params[k])
                    or params[k] < bounds[k][0]
                    or params[k] > bounds[k][1]
                ):
                    return jsonify(
                        {
                            "error": f"{k} must be a number between {bounds[k][0] and {bounds[k][1]}}"
                        }
                    ), 400
        center = WKTElement(f"POINT({params['lon']} {params['lat']})", srid=4326)
        query = query.where(ST_DWithin(center, Event.geo, params["radius_m"]))
    elif missing != len(bounds):
        return jsonify(
            {
                "error": "Radius search requires values supplied for lon, lat, and radius_m together"
            }
        ), 400

    events = db.session.execute(query).scalars()

    return jsonify(events_schema.dump(events.all())), 200


@events_bp.route("/<int:event_id>", methods=["GET"])
def get(event_id):
    event = db.session.execute(
        db.select(Event).filter_by(id=event_id)
    ).scalar_one_or_none()
    if not event:
        return jsonify({"error": "event not found"}), 404
    return jsonify(event_schema.dump(event)), 200
