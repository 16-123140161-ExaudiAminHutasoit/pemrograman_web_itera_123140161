from pyramid.httpexceptions import HTTPBadRequest, HTTPNoContent, HTTPNotFound
from pyramid.view import view_config

from ..schemas.book import BookCreateSchema, BookSchema, BookUpdateSchema
from ..services.author import AuthorService
from ..services.book import BookService
from ._helpers import parse_and_validate


def _get_active_book_or_404(dbsession, book_id: int):
    book = BookService.get_book_by_id(dbsession, book_id)
    if not book or not book.is_active:
        raise HTTPNotFound()
    return book


def _validate_author_exists(dbsession, author_id: int):
    author = AuthorService.get_author_by_id(dbsession, author_id)
    if not author or not author.is_active:
        raise HTTPBadRequest(
            json={'errors': {'author_id': ['Referenced author does not exist']}}
        )


@view_config(route_name='api_v1.books', request_method='GET', renderer='json')
def get_books(request):
    """Get all active books."""
    books = BookService.get_all_books(request.dbsession)
    return BookSchema(many=True).dump(books)


@view_config(route_name='api_v1.books', request_method='POST', renderer='json')
def create_book(request):
    """Create a new book."""
    book_data = parse_and_validate(request, BookCreateSchema())

    _validate_author_exists(request.dbsession, book_data['author_id'])

    if BookService.get_book_by_isbn(request.dbsession, book_data['isbn']):
        raise HTTPBadRequest(
            json={'errors': {'isbn': ['Book with this ISBN already exists']}}
        )

    book = BookService.create_book(request.dbsession, book_data)
    request.response.status = 201
    return BookSchema().dump(book)


@view_config(route_name='api_v1.book', request_method='GET', renderer='json')
def get_book(request):
    """Get book by ID."""
    book_id = int(request.matchdict['id'])
    book = _get_active_book_or_404(request.dbsession, book_id)
    return BookSchema().dump(book)


@view_config(route_name='api_v1.book', request_method='PUT', renderer='json')
def update_book(request):
    """Update an existing book."""
    book_id = int(request.matchdict['id'])
    book = _get_active_book_or_404(request.dbsession, book_id)
    update_data = parse_and_validate(request, BookUpdateSchema())

    if 'author_id' in update_data:
        _validate_author_exists(request.dbsession, update_data['author_id'])

    updated = BookService.update_book(request.dbsession, book, update_data)
    return BookSchema().dump(updated)


@view_config(route_name='api_v1.book', request_method='DELETE')
def delete_book(request):
    """Soft delete a book."""
    book_id = int(request.matchdict['id'])
    book = _get_active_book_or_404(request.dbsession, book_id)
    BookService.delete_book(request.dbsession, book)
    return HTTPNoContent()
