"""
Router for all book-related API endpoints.

This module defines the HTTP interface for the Book resource, handling
incoming requests, delegating work to the repository, and returnin
appropriate responses.
"""

from deps.repository import get_book_repository
from fastapi import APIRouter, Depends
from repositories.book_repository import BookRepositoryProtocol
from schemas.book import BookCreate, BookRead, BookUpdated

router = APIRouter(prefix="/books", tags=["Books"])


@router.post("/", response_model=BookRead)
async def create_book_endpoint(
    book_data: BookCreate,
    repo: BookRepositoryProtocol = Depends(get_book_repository),
):
    """
    Create a new book record in the database.

    Args:
        book_data: The data for the book to create.
        repo: The book repository, injected by FastAPI.

    Returns:
        book: The newly created book object, including it's
            generated ID.

    Raises:
            BookNotCreatedError: If a SQLAlchemyError occurs during
            insertion.
    """
    book = repo.create(book_data)
    return book


@router.get("/", response_model=list[BookRead])
async def get_books_endpoint(
    repo: BookRepositoryProtocol = Depends(get_book_repository),
):
    """
    Retrieve a list of all books in the system.

    Args:
        repo: The book repository, injected by FastAPI.

    Returns:
        list[BookRead]: A list of book objects. Can be empty.
    """
    return repo.list()


# DELETE "/books/{book_id}" - delete a book
@router.delete("/{book_id}")
async def delete_book_endpoint(
    book_id: int,
    repo: BookRepositoryProtocol = Depends(get_book_repository),
):
    """
    Permanently delete a book from the system.

    Args:
        book_id: The ID of the book to delete.
        repo: The book repository, injected by FastAPI.

    Returns:
        String with the notification about successful completion.

    Raises:
        BookNotFoundError: If the book with given ID does not exists.
    """
    repo.delete(book_id)
    return {"message": f"The book with {book_id} ID deleted."}


@router.put("/{book_id}", response_model=BookRead)
async def update_book_endpoint(
    book_id: int,
    book_data: BookUpdated,
    repo: BookRepositoryProtocol = Depends(get_book_repository),
):
    """
    Partially update the details of an existing book.

    Args:
        book_id: The ID of the book to update.
        book_data (BookUpdated): The data to update.
        repo: The book repository, injected by FastAPI.

    Returns:
        result [Book]: The updated book object.

    Raises:
        BookNotFoundError: If the book with given ID does not exists.
        BookUpdateError: If the existing book cannot be updated
             in the database.
    """
    result = repo.update(book_id, book_data)
    return result


@router.get("/search/", response_model=list[BookRead])
async def search_books_endpoint(
    title: str | None = None,
    author: str | None = None,
    year: int | None = None,
    repo: BookRepositoryProtocol = Depends(get_book_repository),
):
    """
    Search for books using optional filters (title, author, year).

    Args:
        title: A string to search for in book titles.
        author: A string to search for in author names.
        year: An exact year to match.
        repo: The book repository, injected by FastAPI.

    Returns:
        list[BookRead]: A list of books matching the search criteria.
    """
    return repo.search(title, author, year)
