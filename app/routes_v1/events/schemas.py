from geoalchemy2.shape import from_shape, to_shape
from marshmallow import ValidationError, fields
from shapely import Point
from shapely.geometry import mapping, shape

from app.extensions import ma
from app.models import Event


class GeographyField(fields.Field):
    def _serialize(self, value, attr, obj, **kwargs):
        if value is None:
            return None
        serialized = mapping(to_shape(value))
        serialized["coordinates"] = list(serialized["coordinates"])
        return serialized

    def _deserialize(self, value, attr, data, **kwargs):
        try:
            geom = shape(value)
        except Exception as err:
            raise ValidationError("Invalid GeoJSON geometry.") from err

        if not isinstance(geom, Point):
            raise ValidationError("Geometry must be a GeoJSON Point.")

        if not (-180 <= geom.x <= 180 and -90 <= geom.y <= 90):
            raise ValidationError("Coordinates out of valid range")

        return from_shape(geom, srid=4326)


class EventSchema(ma.SQLAlchemySchema):
    class Meta:
        model = Event
        load_instance = True

    id = ma.auto_field(dump_only=True)
    name = ma.auto_field()
    description = ma.auto_field()
    location = ma.auto_field()
    geo = GeographyField(required=True)
    starts_at = ma.auto_field()
    ends_at = ma.auto_field()
