"""
SQLAlchemy ORM model representing a book in the 'books' table.

This module defines the structure of the 'books' table in the
database.
"""

from sqlalchemy import Column, Integer, String

from db.database import Base


# Create table named "books"
class Book(Base):
    """
    This class maps to the 'books' table in the database. It's
    attributes correspond to columns in the table.

    Attributes:
        id: The primary key, auto-incrementing unique identifier.
        title: The title of the book. Required.
        author: The author of the book. Required.
        year: The publication year of the book. Optional.
    """

    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    author = Column(String, nullable=False)
    year = Column(Integer, nullable=True)
