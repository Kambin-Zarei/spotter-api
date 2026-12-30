from marshmallow import fields

from app.extensions import ma


class ErrorSchema(ma.Schema):
    code = fields.Int(required=True)
    name = fields.Str(required=True)
    description = fields.Str(required=True)
