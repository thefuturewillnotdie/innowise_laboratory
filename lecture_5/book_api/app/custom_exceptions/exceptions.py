"""
Custom exception classes for the book API.
"""


class BookNotFoundError(Exception):
    """
    Raised when an operation targets a book that does not exists.

    Args:
        book_id: The ID of the book that was not found.
    """

    def __init__(self, book_id):
        self.book_id = book_id
        super().__init__(f"The book with {book_id} ID not found.")


class BookNotCreatedError(Exception):
    """
    Raised when a new book cannot be persisted to the database.

    Args:
        message: A descriptive error message.
    """

    def __init__(self, message: str = "The book was not created."):
        super().__init__(message)


class BookUpdateError(Exception):
    """
    Raised when an existing book cannot be updated in the database.

    Args:
        book_id: The ID of the book that failed to update.
    """

    def __init__(self, book_id):
        self.book_id = book_id
        super().__init__(f"The book with {book_id} ID not updated.")
