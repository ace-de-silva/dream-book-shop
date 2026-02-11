"""
Pytest configuration and fixtures for the Dream Book Shop test suite.

This module provides reusable test fixtures that follow best practices
for testing with dependency injection.
"""

import pytest
import pandas as pd
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))


@pytest.fixture
def sample_book_data() -> pd.DataFrame:
    """
    Provide sample book data for testing.

    Returns:
        DataFrame with sample book records
    """
    return pd.DataFrame({
        'bnb_id': ['BNB001', 'BNB002', 'BNB003', 'BNB004', 'BNB005'],
        'title': [
            'Python Programming',
            'Data Science Handbook',
            'Machine Learning Basics',
            'Web Development',
            'Database Design'
        ],
        'author': [
            'John Doe',
            'Jane Smith',
            'John Doe',
            'Alice Johnson',
            'John Doe'
        ],
        'publisher': [
            'Tech Books Inc',
            'Data Press',
            'Tech Books Inc',
            'Web Publishers',
            'Tech Books Inc'
        ],
        'isbn': [
            '1234567890',
            '',
            '0987654321',
            '1122334455',
            ''
        ],
        'language': [
            'English',
            'English',
            'Spanish',
            'English',
            'French'
        ],
        'year': [2020.0, 2021.0, 2022.0, 2020.0, 2021.0]
    })


@pytest.fixture
def sample_book_data_with_missing_values() -> pd.DataFrame:
    """
    Provide sample book data with missing values for testing edge cases.

    Returns:
        DataFrame with missing values
    """
    return pd.DataFrame({
        'bnb_id': ['BNB001', 'BNB002', 'BNB003'],
        'title': ['Book A', 'Book B', 'Book C'],
        'author': ['Author 1', 'Author 2', 'Author 3'],
        'publisher': ['Publisher X', 'Publisher Y', 'Publisher Z'],
        'isbn': ['1234567890', None, ''],
        'language': ['English', 'Spanish', 'English'],
        'year': [2020.0, None, 2022.0]
    })


@pytest.fixture
def empty_dataframe() -> pd.DataFrame:
    """
    Provide an empty DataFrame for testing edge cases.

    Returns:
        Empty DataFrame with expected columns
    """
    return pd.DataFrame(columns=['bnb_id', 'title', 'author', 'publisher', 'isbn', 'language', 'year'])


@pytest.fixture
def large_sample_data() -> pd.DataFrame:
    """
    Provide a larger dataset for performance testing.

    Returns:
        DataFrame with 1000 sample records
    """
    import numpy as np

    n = 1000
    years = np.random.choice([2018, 2019, 2020, 2021, 2022, 2023], n)
    languages = np.random.choice(['English', 'Spanish', 'French', 'German'], n)
    authors = [f'Author {i % 50}' for i in range(n)]
    publishers = [f'Publisher {i % 20}' for i in range(n)]
    isbns = [f'{i:010d}' if i % 3 != 0 else '' for i in range(n)]

    return pd.DataFrame({
        'bnb_id': [f'BNB{i:04d}' for i in range(n)],
        'title': [f'Book Title {i}' for i in range(n)],
        'author': authors,
        'publisher': publishers,
        'isbn': isbns,
        'language': languages,
        'year': years
    })
