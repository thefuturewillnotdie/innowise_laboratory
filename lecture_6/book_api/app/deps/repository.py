"""
Dependency providers for the application's data layer.

This module contains FastAPI dependencies that inject the database
session and the repository into the path operation functions
(endpoints).
"""

from fastapi import Depends
from repositories.sqlalchemy_book_repository import (
    SQLAlchemyBookRepository,
)
from sqlalchemy.orm import Session

from db.database import SessionLocal


def get_db():
    """
    Dependency that provides a SQLAlchemy database session.

    Yields:
        Session: A single, request-scoped database session.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_book_repository(
    db: Session = Depends(get_db),
) -> SQLAlchemyBookRepository:
    """
    Dependency that provides a configured Book repository instance.

    Args:
        db: The database session provided by the 'get_db' dependency.

    Returns:
        SQLAlchemyBookRepository: A repository instance.
    """
    return SQLAlchemyBookRepository(db)
