from marshmallow import Schema, fields, validate


class AuthorSchema(Schema):
    """Schema for author data validation and serialization."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=2, max=100))
    email = fields.Email(required=True, validate=validate.Length(max=120))
    bio = fields.String(validate=validate.Length(max=500), allow_none=True)
    is_active = fields.Boolean()
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class AuthorCreateSchema(AuthorSchema):
    """Schema for author creation."""

    pass


class AuthorUpdateSchema(Schema):
    """Schema for partial author updates."""

    name = fields.String(validate=validate.Length(min=2, max=100))
    email = fields.Email(validate=validate.Length(max=120))
    bio = fields.String(validate=validate.Length(max=500), allow_none=True)
    is_active = fields.Boolean()
