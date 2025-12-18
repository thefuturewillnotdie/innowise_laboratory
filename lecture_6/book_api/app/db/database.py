"""
Database configuration and connecting setup.

This module provides the core SQLAlchemy components: an engine,
a session factory (SessionLocal), and a declarative Base class
for ORM models.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Define connection URL for the SQLite database file
DATABASE_URL = "sqlite:///./db/books.db"


# Create the SQLAlchemy engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)


# Create database sessions for each request
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


# Create Base class for all ORM models
Base = declarative_base()


def init_db():
    """
    Create all database tables defined by models inheriting from 'Base'.
    """
    Base.metadata.create_all(bind=engine)
