"""
Unit tests for the analysis_engine module.

This module tests all analysis strategies and the analysis engine.
"""

import pytest
import pandas as pd
from analysis_engine import (
    PublicationTrendsAnalysis,
    TopAuthorsAnalysis,
    LanguageDistributionAnalysis,
    PublisherCountsAnalysis,
    MissingISBNAnalysis,
    LanguageYearlyTrendsAnalysis,
    AnalysisEngine
)
from interfaces import AnalysisStrategy


class TestPublicationTrendsAnalysis:
    """Test suite for PublicationTrendsAnalysis."""

    def test_analyze_returns_correct_structure(self, sample_book_data):
        """Test that analysis returns expected data structure."""
        analysis = PublicationTrendsAnalysis()
        result = analysis.analyze(sample_book_data)

        assert 'type' in result
        assert result['type'] == 'line'
        assert 'data' in result
        assert isinstance(result['data'], dict)

    def test_analyze_counts_publications_by_year(self, sample_book_data):
        """Test that publications are correctly counted by year."""
        analysis = PublicationTrendsAnalysis()
        result = analysis.analyze(sample_book_data)

        data = result['data']
        assert data[2020.0] == 2  # Two books in 2020
        assert data[2021.0] == 2  # Two books in 2021
        assert data[2022.0] == 1  # One book in 2022

    def test_analyze_handles_missing_year_column(self):
        """Test handling of data without year column."""
        df = pd.DataFrame({'title': ['Book A']})
        analysis = PublicationTrendsAnalysis()
        result = analysis.analyze(df)

        assert 'error' in result

    def test_analyze_ignores_missing_years(self, sample_book_data_with_missing_values):
        """Test that rows with missing years are excluded."""
        analysis = PublicationTrendsAnalysis()
        result = analysis.analyze(sample_book_data_with_missing_values)

        # Should only count rows with valid years
        data = result['data']
        total_counted = sum(data.values())
        assert total_counted == 2  # Only 2 rows have valid years

    def test_get_name(self):
        """Test that get_name returns correct name."""
        analysis = PublicationTrendsAnalysis()
        assert "Publication Trends" in analysis.get_name()

    def test_implements_analysis_strategy_interface(self):
        """Test that class implements AnalysisStrategy interface."""
        analysis = PublicationTrendsAnalysis()
        assert isinstance(analysis, AnalysisStrategy)


class TestTopAuthorsAnalysis:
    """Test suite for TopAuthorsAnalysis."""

    def test_analyze_returns_top_authors(self, sample_book_data):
        """Test that top authors are identified correctly."""
        analysis = TopAuthorsAnalysis(top_n=5)
        result = analysis.analyze(sample_book_data)

        assert 'type' in result
        assert result['type'] == 'bar'
        assert 'data' in result

        data = result['data']
        # John Doe has 3 books in sample data
        assert 'John Doe' in data
        assert data['John Doe'] == 3

    def test_analyze_respects_top_n_parameter(self, large_sample_data):
        """Test that only top N authors are returned."""
        analysis = TopAuthorsAnalysis(top_n=3)
        result = analysis.analyze(large_sample_data)

        data = result['data']
        assert len(data) <= 3

    def test_analyze_handles_missing_author_column(self):
        """Test handling of data without author column."""
        df = pd.DataFrame({'title': ['Book A']})
        analysis = TopAuthorsAnalysis()
        result = analysis.analyze(df)

        assert 'error' in result

    def test_get_name_includes_top_n(self):
        """Test that name includes the top_n value."""
        analysis = TopAuthorsAnalysis(top_n=10)
        name = analysis.get_name()
        assert "10" in name

    def test_implements_analysis_strategy_interface(self):
        """Test that class implements AnalysisStrategy interface."""
        analysis = TopAuthorsAnalysis()
        assert isinstance(analysis, AnalysisStrategy)


class TestLanguageDistributionAnalysis:
    """Test suite for LanguageDistributionAnalysis."""

    def test_analyze_counts_languages(self, sample_book_data):
        """Test that languages are counted correctly."""
        analysis = LanguageDistributionAnalysis()
        result = analysis.analyze(sample_book_data)

        assert 'type' in result
        assert result['type'] == 'pie'
        assert 'data' in result

        data = result['data']
        assert data['English'] == 3
        assert data['Spanish'] == 1
        assert data['French'] == 1

    def test_analyze_handles_missing_language_column(self):
        """Test handling of data without language column."""
        df = pd.DataFrame({'title': ['Book A']})
        analysis = LanguageDistributionAnalysis()
        result = analysis.analyze(df)

        assert 'error' in result

    def test_get_name(self):
        """Test that get_name returns correct name."""
        analysis = LanguageDistributionAnalysis()
        assert "Language Distribution" in analysis.get_name()

    def test_implements_analysis_strategy_interface(self):
        """Test that class implements AnalysisStrategy interface."""
        analysis = LanguageDistributionAnalysis()
        assert isinstance(analysis, AnalysisStrategy)


class TestPublisherCountsAnalysis:
    """Test suite for PublisherCountsAnalysis."""

    def test_analyze_counts_publishers(self, sample_book_data):
        """Test that publishers are counted correctly."""
        analysis = PublisherCountsAnalysis(top_n=10)
        result = analysis.analyze(sample_book_data)

        assert 'type' in result
        assert result['type'] == 'bar'
        assert 'data' in result

        data = result['data']
        # Tech Books Inc has 3 books
        assert 'Tech Books Inc' in data
        assert data['Tech Books Inc'] == 3

    def test_analyze_respects_top_n(self, large_sample_data):
        """Test that only top N publishers are returned."""
        analysis = PublisherCountsAnalysis(top_n=5)
        result = analysis.analyze(large_sample_data)

        data = result['data']
        assert len(data) <= 5

    def test_analyze_handles_missing_publisher_column(self):
        """Test handling of data without publisher column."""
        df = pd.DataFrame({'title': ['Book A']})
        analysis = PublisherCountsAnalysis()
        result = analysis.analyze(df)

        assert 'error' in result

    def test_implements_analysis_strategy_interface(self):
        """Test that class implements AnalysisStrategy interface."""
        analysis = PublisherCountsAnalysis()
        assert isinstance(analysis, AnalysisStrategy)


class TestMissingISBNAnalysis:
    """Test suite for MissingISBNAnalysis."""

    def test_analyze_counts_missing_isbns(self, sample_book_data):
        """Test that missing ISBNs are counted correctly."""
        analysis = MissingISBNAnalysis()
        result = analysis.analyze(sample_book_data)

        assert 'type' in result
        assert result['type'] == 'pie'
        assert 'stats' in result

        stats = result['stats']
        assert stats['total'] == 5
        assert stats['missing'] == 2  # Two empty ISBNs in sample data
        assert stats['present'] == 3

    def test_analyze_calculates_percentage(self, sample_book_data):
        """Test that missing percentage is calculated correctly."""
        analysis = MissingISBNAnalysis()
        result = analysis.analyze(sample_book_data)

        stats = result['stats']
        expected_percentage = (2 / 5) * 100  # 40%
        assert stats['missing_percentage'] == expected_percentage

    def test_analyze_handles_all_missing_isbns(self):
        """Test handling when all ISBNs are missing."""
        df = pd.DataFrame({
            'bnb_id': ['BNB001', 'BNB002'],
            'title': ['Book A', 'Book B'],
            'author': ['Author 1', 'Author 2'],
            'publisher': ['Publisher X', 'Publisher Y'],
            'isbn': ['', ''],
            'language': ['English', 'Spanish'],
            'year': [2020, 2021]
        })

        analysis = MissingISBNAnalysis()
        result = analysis.analyze(df)

        stats = result['stats']
        assert stats['missing'] == 2
        assert stats['present'] == 0
        assert stats['missing_percentage'] == 100.0

    def test_analyze_handles_no_missing_isbns(self):
        """Test handling when no ISBNs are missing."""
        df = pd.DataFrame({
            'bnb_id': ['BNB001', 'BNB002'],
            'title': ['Book A', 'Book B'],
            'author': ['Author 1', 'Author 2'],
            'publisher': ['Publisher X', 'Publisher Y'],
            'isbn': ['1234567890', '0987654321'],
            'language': ['English', 'Spanish'],
            'year': [2020, 2021]
        })

        analysis = MissingISBNAnalysis()
        result = analysis.analyze(df)

        stats = result['stats']
        assert stats['missing'] == 0
        assert stats['present'] == 2
        assert stats['missing_percentage'] == 0.0

    def test_analyze_handles_missing_isbn_column(self):
        """Test handling of data without ISBN column."""
        df = pd.DataFrame({'title': ['Book A']})
        analysis = MissingISBNAnalysis()
        result = analysis.analyze(df)

        assert 'error' in result

    def test_implements_analysis_strategy_interface(self):
        """Test that class implements AnalysisStrategy interface."""
        analysis = MissingISBNAnalysis()
        assert isinstance(analysis, AnalysisStrategy)


class TestLanguageYearlyTrendsAnalysis:
    """Test suite for LanguageYearlyTrendsAnalysis."""

    def test_analyze_returns_multiline_structure(self, sample_book_data):
        """Test that analysis returns multiline chart structure."""
        analysis = LanguageYearlyTrendsAnalysis(top_languages=5)
        result = analysis.analyze(sample_book_data)

        assert 'type' in result
        assert result['type'] == 'multiline'
        assert 'data' in result
        assert isinstance(result['data'], dict)

    def test_analyze_groups_by_language_and_year(self, sample_book_data):
        """Test that data is grouped correctly by language and year."""
        analysis = LanguageYearlyTrendsAnalysis(top_languages=5)
        result = analysis.analyze(sample_book_data)

        data = result['data']
        # English should have entries for multiple years
        assert 'English' in data
        assert isinstance(data['English'], dict)

    def test_analyze_respects_top_languages_limit(self, large_sample_data):
        """Test that only top N languages are included."""
        analysis = LanguageYearlyTrendsAnalysis(top_languages=3)
        result = analysis.analyze(large_sample_data)

        data = result['data']
        assert len(data) <= 3

    def test_analyze_handles_missing_columns(self):
        """Test handling of data without required columns."""
        df = pd.DataFrame({'title': ['Book A']})
        analysis = LanguageYearlyTrendsAnalysis()
        result = analysis.analyze(df)

        assert 'error' in result

    def test_implements_analysis_strategy_interface(self):
        """Test that class implements AnalysisStrategy interface."""
        analysis = LanguageYearlyTrendsAnalysis()
        assert isinstance(analysis, AnalysisStrategy)


class TestAnalysisEngine:
    """Test suite for the AnalysisEngine orchestrator."""

    def test_register_strategy(self):
        """Test that strategies can be registered."""
        engine = AnalysisEngine()
        strategy = PublicationTrendsAnalysis()

        engine.register_strategy(strategy)
        strategies = engine.get_strategies()

        assert len(strategies) == 1
        assert strategies[0] == strategy

    def test_register_multiple_strategies(self):
        """Test that multiple strategies can be registered."""
        engine = AnalysisEngine()

        strategy1 = PublicationTrendsAnalysis()
        strategy2 = TopAuthorsAnalysis()

        engine.register_strategy(strategy1)
        engine.register_strategy(strategy2)

        strategies = engine.get_strategies()
        assert len(strategies) == 2

    def test_execute_analysis(self, sample_book_data):
        """Test that analysis can be executed."""
        engine = AnalysisEngine()
        strategy = PublicationTrendsAnalysis()

        result = engine.execute_analysis(strategy, sample_book_data)

        assert 'type' in result
        assert 'data' in result

    def test_get_strategies_returns_empty_list_initially(self):
        """Test that engine starts with no strategies."""
        engine = AnalysisEngine()
        strategies = engine.get_strategies()

        assert isinstance(strategies, list)
        assert len(strategies) == 0

    def test_follows_open_closed_principle(self):
        """
        Test that new strategies can be added without modifying engine.

        This demonstrates the Open/Closed Principle.
        """
        # Create a custom strategy for testing
        class CustomAnalysis(AnalysisStrategy):
            def analyze(self, data):
                return {'type': 'custom', 'data': {}}

            def get_name(self):
                return "Custom Analysis"

        engine = AnalysisEngine()
        custom_strategy = CustomAnalysis()

        # Should be able to add without modifying AnalysisEngine
        engine.register_strategy(custom_strategy)
        strategies = engine.get_strategies()

        assert len(strategies) == 1
        assert isinstance(strategies[0], CustomAnalysis)
