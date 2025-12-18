"""
Concrete implementation of the 'BookRepositoryProtocol'
using SQLAlchemy.

This class translates the generic repository interface into actual
database operations for a SQL database via SQLAlchemy ORM.
"""

from custom_exceptions.exceptions import (
    BookNotCreatedError,
    BookNotFoundError,
    BookUpdateError,
)
from models.book import Book
from schemas.book import BookCreate, BookUpdated
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session


class SQLAlchemyBookRepository:
    """
    Repository for Book entities using SQLAlchemy as the ORM.
    """

    def __init__(self, db: Session):
        """
        Initialize the repository with a database session.

        Args:
            db: An active SQLAlchemy session for database operation
        """
        self.db = db

    def get(self, book_id: int) -> Book | None:
        """
        Get a single book by it's ID.

        Args:
            book_id: The primary key of the book

        Returns:
            The Book object if found, otherweise None.
        """
        return self.db.query(Book).filter(Book.id == book_id).first()

    def list(self) -> list[Book]:
        """
        Get all books from the database.

        Returns:
            A list of all Book objects. Potentially empty.
        """
        return self.db.query(Book).all()

    def create(self, data: BookCreate) -> Book:
        """
        Persist a new book to the database.

        Args:
            date: Validated data for the new book.

        Returns:
            The newly created Book object.

        Raises:
            BookNotCreatedError: If a SQLAlchemyError occurs during
            insertion.
        """
        book = Book(title=data.title, author=data.author, year=data.year)
        try:
            self.db.add(book)
            self.db.commit()
            self.db.refresh(book)
        except SQLAlchemyError as e:
            self.db.rollback()
            raise BookNotCreatedError from e

        return book

    def update(self, book_id: int, data: BookUpdated) -> Book | None:
        """
        Partially update an existing book.

        Args:
            book_id: The ID of the book to update.
            data: A schemf containing only the fields to change.

        Returns:
            The updated Book object.

        Raises:
            BookNotFoundError: If no book exists with the given ID.
            BookUpdateError: If a SQLAlchemyError occurs during the
                update.
        """
        book = self.get(book_id)
        if not book:
            raise BookNotFoundError(book_id)

        updates = data.model_dump(exclude_unset=True)
        for key, value in updates.items():
            setattr(book, key, value)

        try:
            self.db.commit()
            self.db.refresh(book)
        except SQLAlchemyError as e:
            self.db.rollback()
            raise BookUpdateError(book_id) from e

        return book

    def delete(self, book_id: int) -> None:
        """
        Delete a book from the database.

        Args:
            book_id: The ID of the book to delete.

        Raises:
            BookNotFoundError: If no book exists with the given ID.
        """
        book = self.get(book_id)

        if not book:
            raise BookNotFoundError(book_id)

        try:
            self.db.delete(book)
            self.db.commit()
        except SQLAlchemyError as e:
            self.db.rollback()
            raise SQLAlchemyError(book_id) from e

    def search(
        self,
        title: str | None = None,
        author: str | None = None,
        year: int | None = None,
    ) -> list[Book]:
        """
        Find books filtered by title, author, and/or year.
        Filters are combined with AND logic.

        Args:
            title: A string to search for within book titles.
            author: A string to search for within author names.
            year: An exact publication year to match.
        """
        final_query = self.db.query(Book)

        filters = []

        if title is not None and title != "":
            filters.append(Book.title.ilike(f"%{title}%"))
        if author is not None and author != "":
            filters.append(Book.author.ilike(f"%{author}%"))
        if year is not None:
            filters.append(Book.year == year)

        if filters:
            final_query = final_query.filter(*filters)

        return final_query.all()
