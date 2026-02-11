"""
Main entry point for the Dream Book Shop data analysis application.

This module orchestrates all components while maintaining loose coupling
through dependency injection (Dependency Inversion Principle).
"""

import sys
import logging
from typing import Optional
import pandas as pd

from interfaces import DataProvider, AnalysisStrategy, Visualizer, UserInterface
from data_providers import CSVDataProvider
from analysis_engine import (
    AnalysisEngine,
    PublicationTrendsAnalysis,
    TopAuthorsAnalysis,
    LanguageDistributionAnalysis,
    PublisherCountsAnalysis,
    MissingISBNAnalysis,
    LanguageYearlyTrendsAnalysis
)
from visualizer import MatplotlibVisualizer, ConsoleVisualizer
from cli import CommandLineInterface


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('dream_book_shop.log'),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)


class Application:
    """
    Main application class that coordinates all components.

    This class uses dependency injection to maintain loose coupling
    between components (Dependency Inversion Principle).
    """

    def __init__(
        self,
        data_provider: DataProvider,
        visualizer: Visualizer,
        ui: UserInterface,
        row_limit: int = 5000
    ):
        """
        Initialize the application with its dependencies.

        Args:
            data_provider: Provider for loading data
            visualizer: Component for visualizing results
            ui: User interface for interaction
            row_limit: Maximum number of rows to process
        """
        self.data_provider = data_provider
        self.visualizer = visualizer
        self.ui = ui
        self.row_limit = row_limit
        self.data: Optional[pd.DataFrame] = None
        self.analysis_engine = AnalysisEngine()

        # Register all available analysis strategies
        self._register_analyses()

    def _register_analyses(self) -> None:
        """
        Register all analysis strategies with the engine.

        This demonstrates the Open/Closed Principle - new analyses
        can be added here without modifying existing code.
        """
        self.analysis_engine.register_strategy(PublicationTrendsAnalysis())
        self.analysis_engine.register_strategy(TopAuthorsAnalysis(top_n=5))
        self.analysis_engine.register_strategy(LanguageDistributionAnalysis())
        self.analysis_engine.register_strategy(PublisherCountsAnalysis(top_n=10))
        self.analysis_engine.register_strategy(MissingISBNAnalysis())
        self.analysis_engine.register_strategy(LanguageYearlyTrendsAnalysis(top_languages=5))

    def load_data(self, file_path: str) -> bool:
        """
        Load data from the specified file.

        Args:
            file_path: Path to the data file

        Returns:
            True if data loaded successfully, False otherwise
        """
        try:
            self.ui.display_loading(f"Loading data from {file_path}...")
            self.data = self.data_provider.load_data(file_path, self.row_limit)
            self.ui.display_success(f"Successfully loaded {len(self.data)} records!")
            logger.info(f"Data loaded: {len(self.data)} rows")
            return True

        except FileNotFoundError:
            self.ui.display_error(f"File not found: {file_path}")
            logger.error(f"File not found: {file_path}")
            return False

        except Exception as e:
            self.ui.display_error(f"Failed to load data: {str(e)}")
            logger.error(f"Error loading data: {str(e)}", exc_info=True)
            return False

    def run_analysis(self, strategy: AnalysisStrategy) -> None:
        """
        Execute an analysis strategy and visualize results.

        Args:
            strategy: The analysis strategy to run
        """
        if self.data is None:
            self.ui.display_error("No data loaded. Please load data first.")
            return

        try:
            self.ui.display_loading(f"Analyzing: {strategy.get_name()}...")

            # Execute analysis
            results = self.analysis_engine.execute_analysis(strategy, self.data)

            self.ui.display_success("Analysis complete!")

            # Visualize results
            self.visualizer.visualize(results, strategy.get_name())

        except Exception as e:
            self.ui.display_error(f"Analysis failed: {str(e)}")
            logger.error(f"Analysis error: {str(e)}", exc_info=True)

    def show_menu(self) -> None:
        """Display the main menu and handle user interaction."""
        strategies = self.analysis_engine.get_strategies()
        menu_options = [strategy.get_name() for strategy in strategies]

        while True:
            choice = self.ui.display_menu(menu_options)

            # Exit option
            if choice >= len(menu_options):
                self.ui.display_message("\nThank you for using Dream Book Shop Analysis Tool!")
                logger.info("Application terminated by user")
                break

            # Run selected analysis
            selected_strategy = strategies[choice]
            self.run_analysis(selected_strategy)

            # Wait for user before showing menu again
            self.ui.wait_for_user()

    def run(self) -> None:
        """
        Main application loop.

        This is the entry point for running the application.
        """
        self.ui.display_header()

        # Get file path from user
        default_file = "books_data.csv"
        self.ui.display_message(f"\nDefault file: {default_file}")

        use_default = self.ui.confirm_action("Use default file?")

        if use_default:
            file_path = default_file
        else:
            file_path = self.ui.get_input("Enter the path to your CSV file: ")

        # Load data
        if not self.load_data(file_path):
            self.ui.display_error("Cannot proceed without data. Exiting.")
            return

        # Display data summary
        self._display_data_summary()

        # Show menu
        self.show_menu()

    def _display_data_summary(self) -> None:
        """Display a summary of the loaded data."""
        if self.data is None:
            return

        print("\n" + "=" * 60)
        print("DATA SUMMARY")
        print("=" * 60)
        print(f"Total Records: {len(self.data)}")
        print(f"Columns: {', '.join(self.data.columns.tolist())}")

        # Show sample data
        if len(self.data) > 0:
            print("\nSample Data (first 3 rows):")
            print(self.data.head(3).to_string())

        print("=" * 60)


def main():
    """
    Main entry point for the application.

    This function creates all dependencies and starts the application.
    """
    try:
        # Create dependencies (Dependency Injection)
        data_provider = CSVDataProvider()
        visualizer = MatplotlibVisualizer(save_plots=False)
        ui = CommandLineInterface()

        # Create and run application
        app = Application(
            data_provider=data_provider,
            visualizer=visualizer,
            ui=ui,
            row_limit=5000
        )

        app.run()

    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user. Exiting...")
        logger.info("Application interrupted by user")
        sys.exit(0)

    except Exception as e:
        print(f"\n\nUnexpected error: {str(e)}")
        logger.error(f"Unexpected error: {str(e)}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
