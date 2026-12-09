from typing import List, Optional
from ..models.author import Author


class AuthorService:
    """Service for author operations."""

    @staticmethod
    def get_all_authors(dbsession) -> List[Author]:
        """Get all active authors."""
        return dbsession.query(Author).filter(Author.is_active == True).all()  # noqa: E712

    @staticmethod
    def get_author_by_id(dbsession, author_id: int) -> Optional[Author]:
        """Get author by ID."""
        return dbsession.get(Author, author_id)

    @staticmethod
    def get_author_by_email(dbsession, email: str) -> Optional[Author]:
        """Get author by email."""
        return dbsession.query(Author).filter(Author.email == email).first()

    @staticmethod
    def create_author(dbsession, author_data: dict) -> Author:
        """Create a new author."""
        author = Author(**author_data)
        dbsession.add(author)
        dbsession.flush()
        return author

    @staticmethod
    def update_author(dbsession, author: Author, update_data: dict) -> Author:
        """Update existing author."""
        for field, value in update_data.items():
            setattr(author, field, value)
        dbsession.add(author)
        dbsession.flush()
        return author

    @staticmethod
    def delete_author(dbsession, author: Author) -> None:
        """Soft delete an author."""
        author.is_active = False
        dbsession.add(author)
        dbsession.flush()
