from typing import List, Optional
from ..models.book import Book


class BookService:
    """Service for book operations."""

    @staticmethod
    def get_all_books(dbsession) -> List[Book]:
        """Get all active books."""
        return dbsession.query(Book).filter(Book.is_active == True).all()  # noqa: E712

    @staticmethod
    def get_books_by_author(dbsession, author_id: int) -> List[Book]:
        """Get all active books by a specific author."""
        return (
            dbsession.query(Book)
            .filter(Book.author_id == author_id, Book.is_active == True)  # noqa: E712
            .all()
        )

    @staticmethod
    def get_book_by_id(dbsession, book_id: int) -> Optional[Book]:
        """Get book by ID."""
        return dbsession.get(Book, book_id)

    @staticmethod
    def get_book_by_isbn(dbsession, isbn: str) -> Optional[Book]:
        """Get book by ISBN."""
        return dbsession.query(Book).filter(Book.isbn == isbn).first()

    @staticmethod
    def create_book(dbsession, book_data: dict) -> Book:
        """Create a new book."""
        book = Book(**book_data)
        dbsession.add(book)
        dbsession.flush()
        return book

    @staticmethod
    def update_book(dbsession, book: Book, update_data: dict) -> Book:
        """Update existing book."""
        for field, value in update_data.items():
            setattr(book, field, value)
        dbsession.add(book)
        dbsession.flush()
        return book

    @staticmethod
    def delete_book(dbsession, book: Book) -> None:
        """Soft delete a book."""
        book.is_active = False
        dbsession.add(book)
        dbsession.flush()
