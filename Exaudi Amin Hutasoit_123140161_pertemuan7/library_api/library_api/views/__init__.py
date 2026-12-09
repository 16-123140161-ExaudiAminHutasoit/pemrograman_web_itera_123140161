# Import views to register them
from .author import (
    create_author,
    delete_author,
    get_author,
    get_author_books,
    get_authors,
    update_author,
)
from .book import (
    create_book,
    delete_book,
    get_book,
    get_books,
    update_book,
)

__all__ = [
    'get_authors',
    'create_author',
    'get_author',
    'get_author_books',
    'update_author',
    'delete_author',
    'get_books',
    'create_book',
    'get_book',
    'update_book',
    'delete_book',
]
