"""
Concrete implementations of data providers.

This module contains classes that load data from various sources,
implementing the DataProvider interface.
"""

import pandas as pd
from typing import Optional
import logging

from interfaces import DataProvider


logger = logging.getLogger(__name__)


class CSVDataProvider(DataProvider):
    """
    Loads data from CSV files.

    This is a concrete implementation of the DataProvider interface,
    allowing for easy substitution with other data sources in the future
    (Open/Closed Principle).
    """

    def load_data(self, source: str, row_limit: int = 5000) -> pd.DataFrame:
        """
        Load data from a CSV file.

        Args:
            source: Path to the CSV file
            row_limit: Maximum number of rows to load (default: 5000)

        Returns:
            DataFrame containing the loaded data

        Raises:
            FileNotFoundError: If the CSV file doesn't exist
            pd.errors.EmptyDataError: If the CSV file is empty
            pd.errors.ParserError: If the CSV file is malformed
        """
        try:
            logger.info(f"Loading data from {source} (limit: {row_limit} rows)")

            # Read CSV with row limit
            df = pd.read_csv(source, nrows=row_limit)

            # Standardize column names (handle variations)
            df.columns = df.columns.str.strip().str.lower()

            # Map common variations to expected column names
            column_mapping = {
                'bnb id': 'bnb_id',
                'bnbid': 'bnb_id',
                'publication year': 'year',
                'pub year': 'year',
                'date': 'year',
            }

            for old_name, new_name in column_mapping.items():
                if old_name in df.columns:
                    df.rename(columns={old_name: new_name}, inplace=True)

            # Validate required columns
            required_columns = ['title', 'author', 'publisher', 'language']
            missing_columns = [col for col in required_columns if col not in df.columns]

            if missing_columns:
                logger.warning(f"Missing columns: {missing_columns}")

            # Clean data
            df = self._clean_data(df)

            logger.info(f"Successfully loaded {len(df)} records")
            return df

        except FileNotFoundError:
            logger.error(f"File not found: {source}")
            raise
        except pd.errors.EmptyDataError:
            logger.error(f"Empty CSV file: {source}")
            raise
        except Exception as e:
            logger.error(f"Error loading data: {str(e)}")
            raise

    def _clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Clean and prepare the data.

        Args:
            df: Raw DataFrame

        Returns:
            Cleaned DataFrame
        """
        # Convert year to numeric, handling errors
        if 'year' in df.columns:
            df['year'] = pd.to_numeric(df['year'], errors='coerce')

        # Handle missing values
        if 'isbn' in df.columns:
            df['isbn'] = df['isbn'].fillna('')

        # Strip whitespace from string columns
        string_columns = df.select_dtypes(include=['object']).columns
        for col in string_columns:
            df[col] = df[col].astype(str).str.strip()

        return df


class MockDataProvider(DataProvider):
    """
    Provides mock data for testing purposes.

    This allows tests to run without requiring actual CSV files
    (Dependency Inversion Principle in action).
    """

    def __init__(self, mock_data: Optional[pd.DataFrame] = None):
        """
        Initialize with optional mock data.

        Args:
            mock_data: DataFrame to return, or None to generate sample data
        """
        self._mock_data = mock_data

    def load_data(self, source: str, row_limit: int = 5000) -> pd.DataFrame:
        """
        Return mock data.

        Args:
            source: Ignored for mock provider
            row_limit: Maximum number of rows to return

        Returns:
            Mock DataFrame
        """
        if self._mock_data is not None:
            return self._mock_data.head(row_limit)

        # Generate sample data
        return pd.DataFrame({
            'bnb_id': ['BNB001', 'BNB002', 'BNB003'],
            'title': ['Book A', 'Book B', 'Book C'],
            'author': ['Author 1', 'Author 2', 'Author 1'],
            'publisher': ['Publisher X', 'Publisher Y', 'Publisher X'],
            'isbn': ['1234567890', '', '0987654321'],
            'language': ['English', 'Spanish', 'English'],
            'year': [2020, 2021, 2022]
        })
