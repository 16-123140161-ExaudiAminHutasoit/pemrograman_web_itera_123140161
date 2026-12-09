from pyramid.httpexceptions import HTTPBadRequest, HTTPNoContent, HTTPNotFound
from pyramid.view import view_config

from ..schemas.author import (
    AuthorCreateSchema,
    AuthorSchema,
    AuthorUpdateSchema,
)
from ..schemas.book import BookSchema
from ..services.author import AuthorService
from ..services.book import BookService
from ._helpers import parse_and_validate


def _get_active_author_or_404(dbsession, author_id: int):
    author = AuthorService.get_author_by_id(dbsession, author_id)
    if not author or not author.is_active:
        raise HTTPNotFound()
    return author


@view_config(route_name='api_v1.authors', request_method='GET', renderer='json')
def get_authors(request):
    """Get all active authors."""
    authors = AuthorService.get_all_authors(request.dbsession)
    return AuthorSchema(many=True).dump(authors)


@view_config(route_name='api_v1.authors', request_method='POST', renderer='json')
def create_author(request):
    """Create a new author."""
    author_data = parse_and_validate(request, AuthorCreateSchema())

    if AuthorService.get_author_by_email(request.dbsession, author_data['email']):
        raise HTTPBadRequest(
            json={'errors': {'email': ['Author with this email already exists']}}
        )

    author = AuthorService.create_author(request.dbsession, author_data)
    request.response.status = 201
    return AuthorSchema().dump(author)


@view_config(route_name='api_v1.author', request_method='GET', renderer='json')
def get_author(request):
    """Get author by ID."""
    author_id = int(request.matchdict['id'])
    author = _get_active_author_or_404(request.dbsession, author_id)
    return AuthorSchema().dump(author)


@view_config(route_name='api_v1.author_books', request_method='GET', renderer='json')
def get_author_books(request):
    """Get all active books for a specific author."""
    author_id = int(request.matchdict['id'])
    _get_active_author_or_404(request.dbsession, author_id)
    books = BookService.get_books_by_author(request.dbsession, author_id)
    return BookSchema(many=True).dump(books)


@view_config(route_name='api_v1.author', request_method='PUT', renderer='json')
def update_author(request):
    """Update an existing author."""
    author_id = int(request.matchdict['id'])
    author = _get_active_author_or_404(request.dbsession, author_id)
    update_data = parse_and_validate(request, AuthorUpdateSchema())

    if 'email' in update_data and update_data['email'] != author.email:
        if AuthorService.get_author_by_email(request.dbsession, update_data['email']):
            raise HTTPBadRequest(
                json={'errors': {'email': ['Author with this email already exists']}}
            )

    updated = AuthorService.update_author(request.dbsession, author, update_data)
    return AuthorSchema().dump(updated)


@view_config(route_name='api_v1.author', request_method='DELETE')
def delete_author(request):
    """Soft delete an author."""
    author_id = int(request.matchdict['id'])
    author = _get_active_author_or_404(request.dbsession, author_id)
    AuthorService.delete_author(request.dbsession, author)
    return HTTPNoContent()
