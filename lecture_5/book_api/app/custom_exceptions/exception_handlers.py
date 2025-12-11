"""
Global exception handlers for the FastAPI application.
"""

from custom_exceptions.exceptions import (
    BookNotCreatedError,
    BookNotFoundError,
    BookUpdateError,
)
from fastapi import Request, status
from fastapi.responses import JSONResponse


async def book_not_found_handler(request: Request, exc: Exception):
    assert isinstance(exc, BookNotFoundError)
    """
    Handles 'BookNotFoundError' by returning a 404 Found response.

    Args:
        request: The original HTTP request.
        exc: The cought exception.

    Returns:
        JSONResponse: A response with HTTP 404 status and error detail.
    """
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"detail": str(exc)},
    )


async def book_create_error_handler(request: Request, exc: Exception):
    """
    Handles 'BookNotCreatedError' by returning
    a 400 Bad Request response. Typically raised due to invalid data or
    database constraints.

    Args:
        request: The original HTTP request.
        exc: The cought exception.

    Returns:
        JSONResponse: A response with HTTP 400 status and error detail.
    """
    assert isinstance(exc, BookNotCreatedError)
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"detail": str(exc)},
    )


async def book_update_error_handler(request: Request, exc: Exception):
    """
    Handles 'BookUpdateError' by returning a 500 Internal Server Error
    response.

    Args:
        request: The original HTTP request.
        exc: The cought exception.

    Returns:
        JSONResponse: A response with HTTP 500 status and error detail.
    """
    assert isinstance(exc, BookUpdateError)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": str(exc)},
    )
