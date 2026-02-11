"""
Abstract interfaces for the Dream Book Shop data analysis application.

This module defines the contracts that concrete implementations must follow,
adhering to the Dependency Inversion Principle (SOLID).
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any
import pandas as pd


class DataProvider(ABC):
    """
    Abstract interface for data providers.

    This allows the application to depend on abstractions rather than
    concrete file loaders (Dependency Inversion Principle).
    """

    @abstractmethod
    def load_data(self, source: str, row_limit: int = 5000) -> pd.DataFrame:
        """
        Load data from a source.

        Args:
            source: The data source identifier (e.g., file path)
            row_limit: Maximum number of rows to load

        Returns:
            DataFrame containing the loaded data
        """
        pass


class AnalysisStrategy(ABC):
    """
    Abstract interface for analysis strategies.

    This follows the Strategy Pattern and Liskov Substitution Principle,
    allowing different analysis types to be used interchangeably.
    """

    @abstractmethod
    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Perform analysis on the provided data.

        Args:
            data: DataFrame to analyze

        Returns:
            Dictionary containing analysis results
        """
        pass

    @abstractmethod
    def get_name(self) -> str:
        """
        Get the name of this analysis.

        Returns:
            Human-readable name of the analysis
        """
        pass


class Visualizer(ABC):
    """
    Abstract interface for data visualization.

    This keeps visualization logic separate from analysis logic
    (Single Responsibility Principle).
    """

    @abstractmethod
    def visualize(self, data: Dict[str, Any], title: str) -> None:
        """
        Create a visualization from analysis results.

        Args:
            data: Analysis results to visualize
            title: Title for the visualization
        """
        pass


class UserInterface(ABC):
    """
    Abstract interface for user interaction.

    This separates the UI logic from the business logic
    (Interface Segregation Principle).
    """

    @abstractmethod
    def display_menu(self, options: List[str]) -> int:
        """
        Display a menu and get user selection.

        Args:
            options: List of menu options

        Returns:
            Index of selected option
        """
        pass

    @abstractmethod
    def display_message(self, message: str) -> None:
        """
        Display a message to the user.

        Args:
            message: Message to display
        """
        pass

    @abstractmethod
    def get_input(self, prompt: str) -> str:
        """
        Get input from the user.

        Args:
            prompt: Prompt to display

        Returns:
            User input string
        """
        pass
