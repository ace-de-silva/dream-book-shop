"""
Unit tests for the data_providers module.

This module tests data loading functionality with mocked data.
"""

import pytest
import pandas as pd
from unittest.mock import Mock, patch, mock_open
from data_providers import CSVDataProvider, MockDataProvider


class TestCSVDataProvider:
    """Test suite for the CSVDataProvider class."""

    def test_mock_data_provider_with_custom_data(self, sample_book_data):
        """Test MockDataProvider with custom data."""
        provider = MockDataProvider(mock_data=sample_book_data)
        result = provider.load_data("dummy_path.csv")

        assert len(result) == 5
        assert list(result.columns) == ['bnb_id', 'title', 'author', 'publisher', 'isbn', 'language', 'year']

    def test_mock_data_provider_without_data(self):
        """Test MockDataProvider generates sample data when none provided."""
        provider = MockDataProvider()
        result = provider.load_data("dummy_path.csv")

        assert len(result) > 0
        assert 'title' in result.columns
        assert 'author' in result.columns

    def test_mock_data_provider_respects_row_limit(self, large_sample_data):
        """Test that MockDataProvider respects row_limit parameter."""
        provider = MockDataProvider(mock_data=large_sample_data)
        result = provider.load_data("dummy_path.csv", row_limit=100)

        assert len(result) == 100

    @patch('pandas.read_csv')
    def test_csv_provider_loads_data_successfully(self, mock_read_csv, sample_book_data):
        """Test that CSVDataProvider loads data correctly."""
        # Setup mock
        mock_read_csv.return_value = sample_book_data.copy()

        # Test
        provider = CSVDataProvider()
        result = provider.load_data("test.csv", row_limit=5000)

        # Verify
        mock_read_csv.assert_called_once()
        assert len(result) == 5
        assert 'title' in result.columns

    @patch('pandas.read_csv')
    def test_csv_provider_respects_row_limit(self, mock_read_csv, sample_book_data):
        """Test that CSVDataProvider respects row_limit."""
        mock_read_csv.return_value = sample_book_data.copy()

        provider = CSVDataProvider()
        provider.load_data("test.csv", row_limit=100)

        # Check that nrows parameter was passed
        call_kwargs = mock_read_csv.call_args[1]
        assert call_kwargs['nrows'] == 100

    @patch('pandas.read_csv')
    def test_csv_provider_handles_file_not_found(self, mock_read_csv):
        """Test that CSVDataProvider handles missing files properly."""
        mock_read_csv.side_effect = FileNotFoundError("File not found")

        provider = CSVDataProvider()

        with pytest.raises(FileNotFoundError):
            provider.load_data("nonexistent.csv")

    @patch('pandas.read_csv')
    def test_csv_provider_handles_empty_file(self, mock_read_csv):
        """Test that CSVDataProvider handles empty files."""
        mock_read_csv.side_effect = pd.errors.EmptyDataError("No data")

        provider = CSVDataProvider()

        with pytest.raises(pd.errors.EmptyDataError):
            provider.load_data("empty.csv")

    @patch('pandas.read_csv')
    def test_csv_provider_cleans_column_names(self, mock_read_csv):
        """Test that CSVDataProvider standardizes column names."""
        # Create data with non-standard column names
        messy_data = pd.DataFrame({
            'BNB ID': ['BNB001'],
            'Title': ['Test Book'],
            'Author': ['Test Author'],
            'Publisher': ['Test Publisher'],
            'ISBN': ['1234567890'],
            'Language': ['English'],
            'Publication Year': [2020]
        })

        mock_read_csv.return_value = messy_data

        provider = CSVDataProvider()
        result = provider.load_data("test.csv")

        # Check that columns were standardized
        assert 'bnb_id' in result.columns or 'bnb id' in result.columns
        assert 'year' in result.columns

    @patch('pandas.read_csv')
    def test_csv_provider_handles_missing_isbn(self, mock_read_csv, sample_book_data_with_missing_values):
        """Test that CSVDataProvider handles missing ISBN values."""
        mock_read_csv.return_value = sample_book_data_with_missing_values.copy()

        provider = CSVDataProvider()
        result = provider.load_data("test.csv")

        # Check that missing ISBNs are handled as empty strings
        assert result['isbn'].notna().all()  # Should be filled with empty strings

    @patch('pandas.read_csv')
    def test_csv_provider_converts_year_to_numeric(self, mock_read_csv):
        """Test that CSVDataProvider converts year to numeric type."""
        data = pd.DataFrame({
            'bnb_id': ['BNB001', 'BNB002'],
            'title': ['Book A', 'Book B'],
            'author': ['Author 1', 'Author 2'],
            'publisher': ['Publisher X', 'Publisher Y'],
            'isbn': ['1234567890', '0987654321'],
            'language': ['English', 'Spanish'],
            'year': ['2020', 'invalid']  # Mix of valid and invalid years
        })

        mock_read_csv.return_value = data

        provider = CSVDataProvider()
        result = provider.load_data("test.csv")

        # Check that year column is numeric
        assert pd.api.types.is_numeric_dtype(result['year'])
        # Invalid years should be NaN
        assert result['year'].iloc[1] is pd.NA or pd.isna(result['year'].iloc[1])


class TestMockDataProvider:
    """Additional tests specifically for MockDataProvider."""

    def test_implements_data_provider_interface(self):
        """Test that MockDataProvider implements the DataProvider interface."""
        from interfaces import DataProvider

        provider = MockDataProvider()
        assert isinstance(provider, DataProvider)

    def test_returns_dataframe(self):
        """Test that load_data returns a pandas DataFrame."""
        provider = MockDataProvider()
        result = provider.load_data("test.csv")

        assert isinstance(result, pd.DataFrame)

    def test_generated_data_has_expected_structure(self):
        """Test that auto-generated mock data has the expected structure."""
        provider = MockDataProvider()
        result = provider.load_data("test.csv")

        expected_columns = ['bnb_id', 'title', 'author', 'publisher', 'isbn', 'language', 'year']
        for col in expected_columns:
            assert col in result.columns
