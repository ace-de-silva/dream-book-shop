"""
Analysis strategies for book data.

This module implements various analysis strategies, each adhering to the
Single Responsibility Principle and allowing for easy extension
(Open/Closed Principle).
"""

import pandas as pd
from typing import Dict, Any, List
from collections import Counter
import logging

from interfaces import AnalysisStrategy


logger = logging.getLogger(__name__)


class PublicationTrendsAnalysis(AnalysisStrategy):
    """
    Analyzes publication trends by year.

    This strategy counts the number of publications per year.
    """

    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Analyze publication trends by year.

        Args:
            data: DataFrame containing book data

        Returns:
            Dictionary with years as keys and publication counts as values
        """
        logger.info("Performing publication trends analysis")

        if 'year' not in data.columns:
            logger.warning("Year column not found in data")
            return {'error': 'Year column not found'}

        # Remove rows with missing years
        valid_data = data[data['year'].notna()]

        # Count publications per year
        year_counts = valid_data['year'].value_counts().sort_index()

        result = {
            'type': 'line',
            'data': year_counts.to_dict(),
            'xlabel': 'Year',
            'ylabel': 'Number of Publications'
        }

        logger.info(f"Found {len(year_counts)} years with publications")
        return result

    def get_name(self) -> str:
        """Get the name of this analysis."""
        return "Publication Trends (Yearly)"


class TopAuthorsAnalysis(AnalysisStrategy):
    """
    Analyzes the top authors by publication count.

    This strategy identifies the most prolific authors.
    """

    def __init__(self, top_n: int = 5):
        """
        Initialize the analysis.

        Args:
            top_n: Number of top authors to return (default: 5)
        """
        self.top_n = top_n

    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Find the top N authors by publication count.

        Args:
            data: DataFrame containing book data

        Returns:
            Dictionary with author names and publication counts
        """
        logger.info(f"Performing top {self.top_n} authors analysis")

        if 'author' not in data.columns:
            logger.warning("Author column not found in data")
            return {'error': 'Author column not found'}

        # Count publications per author
        author_counts = data['author'].value_counts().head(self.top_n)

        result = {
            'type': 'bar',
            'data': author_counts.to_dict(),
            'xlabel': 'Author',
            'ylabel': 'Number of Publications'
        }

        logger.info(f"Top author: {author_counts.index[0]} with {author_counts.iloc[0]} publications")
        return result

    def get_name(self) -> str:
        """Get the name of this analysis."""
        return f"Top {self.top_n} Authors"


class LanguageDistributionAnalysis(AnalysisStrategy):
    """
    Analyzes the distribution of books by language.

    This strategy shows what percentage of books are in each language.
    """

    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Analyze language distribution.

        Args:
            data: DataFrame containing book data

        Returns:
            Dictionary with languages and their counts
        """
        logger.info("Performing language distribution analysis")

        if 'language' not in data.columns:
            logger.warning("Language column not found in data")
            return {'error': 'Language column not found'}

        # Count books per language
        language_counts = data['language'].value_counts()

        result = {
            'type': 'pie',
            'data': language_counts.to_dict(),
            'xlabel': 'Language',
            'ylabel': 'Count'
        }

        logger.info(f"Found {len(language_counts)} different languages")
        return result

    def get_name(self) -> str:
        """Get the name of this analysis."""
        return "Language Distribution"


class PublisherCountsAnalysis(AnalysisStrategy):
    """
    Analyzes publisher statistics.

    This strategy shows the distribution of publishers.
    """

    def __init__(self, top_n: int = 10):
        """
        Initialize the analysis.

        Args:
            top_n: Number of top publishers to return (default: 10)
        """
        self.top_n = top_n

    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Analyze publisher counts.

        Args:
            data: DataFrame containing book data

        Returns:
            Dictionary with publisher names and counts
        """
        logger.info(f"Performing top {self.top_n} publishers analysis")

        if 'publisher' not in data.columns:
            logger.warning("Publisher column not found in data")
            return {'error': 'Publisher column not found'}

        # Count publications per publisher
        publisher_counts = data['publisher'].value_counts().head(self.top_n)

        result = {
            'type': 'bar',
            'data': publisher_counts.to_dict(),
            'xlabel': 'Publisher',
            'ylabel': 'Number of Publications'
        }

        logger.info(f"Top publisher: {publisher_counts.index[0]} with {publisher_counts.iloc[0]} publications")
        return result

    def get_name(self) -> str:
        """Get the name of this analysis."""
        return f"Top {self.top_n} Publishers"


class MissingISBNAnalysis(AnalysisStrategy):
    """
    Analyzes missing ISBN data.

    This strategy calculates the count and percentage of books without ISBNs.
    """

    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Analyze missing ISBN data.

        Args:
            data: DataFrame containing book data

        Returns:
            Dictionary with missing ISBN statistics
        """
        logger.info("Performing missing ISBN analysis")

        if 'isbn' not in data.columns:
            logger.warning("ISBN column not found in data")
            return {'error': 'ISBN column not found'}

        total_books = len(data)

        # Count missing ISBNs (empty strings or NaN)
        missing_isbn = data['isbn'].isna() | (data['isbn'].astype(str).str.strip() == '')
        missing_count = missing_isbn.sum()
        present_count = total_books - missing_count

        missing_percentage = (missing_count / total_books * 100) if total_books > 0 else 0

        result = {
            'type': 'pie',
            'data': {
                'With ISBN': present_count,
                'Missing ISBN': missing_count
            },
            'stats': {
                'total': total_books,
                'missing': missing_count,
                'present': present_count,
                'missing_percentage': missing_percentage
            },
            'xlabel': 'ISBN Status',
            'ylabel': 'Count'
        }

        logger.info(f"Missing ISBNs: {missing_count}/{total_books} ({missing_percentage:.2f}%)")
        return result

    def get_name(self) -> str:
        """Get the name of this analysis."""
        return "Missing ISBN Analysis"


class LanguageYearlyTrendsAnalysis(AnalysisStrategy):
    """
    Analyzes publication trends categorized by language.

    This strategy shows how publications in different languages
    have evolved over time.
    """

    def __init__(self, top_languages: int = 5):
        """
        Initialize the analysis.

        Args:
            top_languages: Number of top languages to analyze (default: 5)
        """
        self.top_languages = top_languages

    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Analyze yearly trends by language.

        Args:
            data: DataFrame containing book data

        Returns:
            Dictionary with yearly trends for each language
        """
        logger.info("Performing language-categorized yearly trends analysis")

        if 'language' not in data.columns or 'year' not in data.columns:
            logger.warning("Required columns not found")
            return {'error': 'Language or year column not found'}

        # Filter valid data
        valid_data = data[(data['year'].notna()) & (data['language'].notna())]

        # Get top languages
        top_langs = valid_data['language'].value_counts().head(self.top_languages).index.tolist()

        # Create data structure for each language
        trends_data = {}
        for lang in top_langs:
            lang_data = valid_data[valid_data['language'] == lang]
            year_counts = lang_data['year'].value_counts().sort_index()
            trends_data[lang] = year_counts.to_dict()

        result = {
            'type': 'multiline',
            'data': trends_data,
            'xlabel': 'Year',
            'ylabel': 'Number of Publications'
        }

        logger.info(f"Analyzed trends for {len(top_langs)} languages")
        return result

    def get_name(self) -> str:
        """Get the name of this analysis."""
        return "Language-Categorized Yearly Trends"


class AnalysisEngine:
    """
    Orchestrates different analysis strategies.

    This class follows the Open/Closed Principle - it's open for extension
    (new strategies can be added) but closed for modification.
    """

    def __init__(self):
        """Initialize the analysis engine with available strategies."""
        self._strategies: List[AnalysisStrategy] = []

    def register_strategy(self, strategy: AnalysisStrategy) -> None:
        """
        Register a new analysis strategy.

        Args:
            strategy: The analysis strategy to register
        """
        self._strategies.append(strategy)
        logger.info(f"Registered strategy: {strategy.get_name()}")

    def get_strategies(self) -> List[AnalysisStrategy]:
        """
        Get all registered strategies.

        Returns:
            List of available analysis strategies
        """
        return self._strategies

    def execute_analysis(self, strategy: AnalysisStrategy, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Execute a specific analysis strategy.

        Args:
            strategy: The strategy to execute
            data: The data to analyze

        Returns:
            Analysis results
        """
        logger.info(f"Executing analysis: {strategy.get_name()}")
        return strategy.analyze(data)
