"""
Unit tests for the models module.

This module tests the Book data model.
"""

import pytest
from models import Book


class TestBook:
    """Test suite for the Book class."""

    def test_book_creation(self):
        """Test that a Book can be created with all attributes."""
        book = Book(
            bnb_id='BNB001',
            title='Test Book',
            author='Test Author',
            publisher='Test Publisher',
            isbn='1234567890',
            language='English',
            year=2020
        )

        assert book.bnb_id == 'BNB001'
        assert book.title == 'Test Book'
        assert book.author == 'Test Author'
        assert book.publisher == 'Test Publisher'
        assert book.isbn == '1234567890'
        assert book.language == 'English'
        assert book.year == 2020

    def test_book_with_optional_fields(self):
        """Test that a Book can be created with None values for optional fields."""
        book = Book(
            bnb_id='BNB002',
            title='Another Book',
            author='Another Author',
            publisher='Another Publisher',
            isbn=None,
            language='Spanish',
            year=None
        )

        assert book.isbn is None
        assert book.year is None

    def test_has_isbn_with_valid_isbn(self):
        """Test has_isbn returns True when ISBN is present."""
        book = Book(
            bnb_id='BNB003',
            title='Book',
            author='Author',
            publisher='Publisher',
            isbn='1234567890',
            language='English',
            year=2021
        )

        assert book.has_isbn() is True

    def test_has_isbn_with_empty_isbn(self):
        """Test has_isbn returns False when ISBN is empty string."""
        book = Book(
            bnb_id='BNB004',
            title='Book',
            author='Author',
            publisher='Publisher',
            isbn='',
            language='English',
            year=2021
        )

        assert book.has_isbn() is False

    def test_has_isbn_with_whitespace_isbn(self):
        """Test has_isbn returns False when ISBN is only whitespace."""
        book = Book(
            bnb_id='BNB005',
            title='Book',
            author='Author',
            publisher='Publisher',
            isbn='   ',
            language='English',
            year=2021
        )

        assert book.has_isbn() is False

    def test_has_isbn_with_none_isbn(self):
        """Test has_isbn returns False when ISBN is None."""
        book = Book(
            bnb_id='BNB006',
            title='Book',
            author='Author',
            publisher='Publisher',
            isbn=None,
            language='English',
            year=2021
        )

        assert book.has_isbn() is False

    def test_book_repr(self):
        """Test the string representation of a Book."""
        book = Book(
            bnb_id='BNB007',
            title='Repr Test',
            author='Test Author',
            publisher='Test Publisher',
            isbn='1234567890',
            language='English',
            year=2022
        )

        repr_str = repr(book)
        assert 'Repr Test' in repr_str
        assert 'Test Author' in repr_str
        assert '2022' in repr_str
