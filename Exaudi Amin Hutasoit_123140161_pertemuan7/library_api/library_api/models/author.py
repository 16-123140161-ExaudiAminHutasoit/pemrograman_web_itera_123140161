from sqlalchemy import Boolean, Column, String, Text
from sqlalchemy.orm import relationship
from .base import BaseModel


class Author(BaseModel):
    """Model for authors."""

    __tablename__ = 'authors'

    name = Column(String(100), nullable=False, index=True)
    email = Column(String(120), unique=True, nullable=False)
    bio = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)

    books = relationship('Book', back_populates='author', lazy='selectin')

    def __repr__(self):
        return f"<Author(name='{self.name}', email='{self.email}')>"
