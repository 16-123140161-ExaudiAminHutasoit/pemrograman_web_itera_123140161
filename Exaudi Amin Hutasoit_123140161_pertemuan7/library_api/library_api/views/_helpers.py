from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPBadRequest


def parse_and_validate(request, schema):
    """Parse JSON request body and validate it using the given Marshmallow schema."""
    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})

    try:
        return schema.load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})
