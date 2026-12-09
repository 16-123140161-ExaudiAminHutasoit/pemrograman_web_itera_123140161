from marshmallow import Schema, fields, validate


class AuthorSummarySchema(Schema):
    """Nested summary schema for book's author."""

    id = fields.Integer(dump_only=True)
    name = fields.String(dump_only=True)
    email = fields.Email(dump_only=True)


class BookSchema(Schema):
    """Schema for book data validation and serialization."""

    id = fields.Integer(dump_only=True)
    title = fields.String(required=True, validate=validate.Length(min=2, max=150))
    isbn = fields.String(required=True, validate=validate.Length(min=5, max=20))
    published_year = fields.Integer(
        required=True, validate=validate.Range(min=1000, max=2100)
    )
    price = fields.Float(required=True, validate=validate.Range(min=0.01))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    author_id = fields.Integer(required=True, validate=validate.Range(min=1))
    author = fields.Nested(AuthorSummarySchema, dump_only=True)
    is_active = fields.Boolean()
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class BookCreateSchema(BookSchema):
    """Schema for book creation."""

    pass


class BookUpdateSchema(Schema):
    """Schema for partial book updates (ISBN is immutable)."""

    title = fields.String(validate=validate.Length(min=2, max=150))
    published_year = fields.Integer(validate=validate.Range(min=1000, max=2100))
    price = fields.Float(validate=validate.Range(min=0.01))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    author_id = fields.Integer(validate=validate.Range(min=1))
    is_active = fields.Boolean()
