"""
Demonstration script for Dream Book Shop application.

This script demonstrates the application's functionality programmatically
without requiring interactive user input.
"""

import sys
import pandas as pd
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
from visualizer import ConsoleVisualizer
from cli import CommandLineInterface


def main():
    """Run a demonstration of the application."""
    print("\n" + "=" * 70)
    print("DREAM BOOK SHOP - DEMONSTRATION RUN")
    print("=" * 70)

    # Initialize components
    print("\n[1] Initializing components...")
    data_provider = CSVDataProvider()
    visualizer = ConsoleVisualizer()  # Using console visualizer for demo

    # Load data
    print("\n[2] Loading data from books_data.csv...")
    try:
        data = data_provider.load_data("books_data.csv", row_limit=5000)
        print(f"[SUCCESS] Loaded {len(data)} records")

        # Display data summary
        print("\n[3] Data Summary:")
        print(f"  - Total Records: {len(data)}")
        print(f"  - Columns: {', '.join(data.columns.tolist())}")
        print(f"  - Date Range: {int(data['year'].min())} - {int(data['year'].max())}")
        print(f"  - Languages: {data['language'].nunique()}")
        print(f"  - Authors: {data['author'].nunique()}")
        print(f"  - Publishers: {data['publisher'].nunique()}")

    except FileNotFoundError:
        print("[ERROR] File not found. Please run: python generate_sample_data.py")
        return
    except Exception as e:
        print(f"[ERROR] Failed to load data: {e}")
        return

    # Initialize analysis engine
    print("\n[4] Initializing analysis engine...")
    engine = AnalysisEngine()

    # Register all analysis strategies
    strategies = [
        PublicationTrendsAnalysis(),
        TopAuthorsAnalysis(top_n=5),
        LanguageDistributionAnalysis(),
        PublisherCountsAnalysis(top_n=10),
        MissingISBNAnalysis(),
        LanguageYearlyTrendsAnalysis(top_languages=5)
    ]

    for strategy in strategies:
        engine.register_strategy(strategy)
        print(f"  - Registered: {strategy.get_name()}")

    # Run each analysis
    print("\n[5] Running Analyses...")
    print("=" * 70)

    for i, strategy in enumerate(strategies, 1):
        print(f"\n--- Analysis {i}/{len(strategies)}: {strategy.get_name()} ---")

        try:
            # Execute analysis
            result = engine.execute_analysis(strategy, data)

            # Visualize using console visualizer
            visualizer.visualize(result, strategy.get_name())

        except Exception as e:
            print(f"[ERROR] Analysis failed: {e}")

    print("\n" + "=" * 70)
    print("DEMONSTRATION COMPLETED")
    print("=" * 70)
    print("\nTo run the interactive version, use: python main.py")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()
