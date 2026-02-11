"""
Data models for the Dream Book Shop application.

This module defines the data structures used throughout the application.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Book:
    """
    Represents a book in the Dream Book Shop catalog.

    Attributes:
        bnb_id: British National Bibliography ID
        title: Book title
        author: Book author(s)
        publisher: Publishing company
        isbn: International Standard Book Number
        language: Language of publication
        year: Year of publication
    """

    bnb_id: str
    title: str
    author: str
    publisher: str
    isbn: Optional[str]
    language: str
    year: Optional[int]

    def has_isbn(self) -> bool:
        """
        Check if the book has a valid ISBN.

        Returns:
            True if ISBN exists and is not empty, False otherwise
        """
        return self.isbn is not None and str(self.isbn).strip() != ""

    def __repr__(self) -> str:
        """String representation of the Book."""
        return f"Book(title='{self.title}', author='{self.author}', year={self.year})"
