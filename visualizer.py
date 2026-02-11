"""
Visualization module for analysis results.

This module implements various visualization strategies using matplotlib,
adhering to the Single Responsibility Principle.
"""

import matplotlib.pyplot as plt
from typing import Dict, Any
import logging

from interfaces import Visualizer


logger = logging.getLogger(__name__)


class MatplotlibVisualizer(Visualizer):
    """
    Implements visualization using matplotlib.

    This class is responsible solely for creating visualizations,
    separated from analysis logic (Single Responsibility Principle).
    """

    def __init__(self, save_plots: bool = False, output_dir: str = "./plots"):
        """
        Initialize the visualizer.

        Args:
            save_plots: Whether to save plots to disk (default: False)
            output_dir: Directory to save plots (default: "./plots")
        """
        self.save_plots = save_plots
        self.output_dir = output_dir

        # Set style for better-looking plots
        plt.style.use('seaborn-v0_8-darkgrid')

    def visualize(self, data: Dict[str, Any], title: str) -> None:
        """
        Create a visualization based on the data type.

        Args:
            data: Analysis results containing 'type' and 'data' keys
            title: Title for the visualization
        """
        if 'error' in data:
            logger.error(f"Cannot visualize data with error: {data['error']}")
            print(f"\nError: {data['error']}")
            return

        viz_type = data.get('type', 'bar')

        logger.info(f"Creating {viz_type} visualization: {title}")

        if viz_type == 'bar':
            self._create_bar_chart(data, title)
        elif viz_type == 'line':
            self._create_line_chart(data, title)
        elif viz_type == 'pie':
            self._create_pie_chart(data, title)
        elif viz_type == 'multiline':
            self._create_multiline_chart(data, title)
        else:
            logger.warning(f"Unknown visualization type: {viz_type}")
            print(f"\nWarning: Unknown visualization type: {viz_type}")

    def _create_bar_chart(self, data: Dict[str, Any], title: str) -> None:
        """
        Create a bar chart.

        Args:
            data: Data dictionary with chart data
            title: Chart title
        """
        chart_data = data.get('data', {})

        if not chart_data:
            print("\nNo data to visualize.")
            return

        fig, ax = plt.subplots(figsize=(12, 6))

        keys = list(chart_data.keys())
        values = list(chart_data.values())

        bars = ax.bar(keys, values, color='skyblue', edgecolor='navy', alpha=0.7)

        # Add value labels on top of bars
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2., height,
                    f'{int(height)}',
                    ha='center', va='bottom', fontsize=9)

        ax.set_xlabel(data.get('xlabel', 'Category'), fontsize=12, fontweight='bold')
        ax.set_ylabel(data.get('ylabel', 'Count'), fontsize=12, fontweight='bold')
        ax.set_title(title, fontsize=14, fontweight='bold', pad=20)

        # Rotate x-axis labels if there are many items
        if len(keys) > 10:
            plt.xticks(rotation=45, ha='right')
        elif len(keys) > 5:
            plt.xticks(rotation=30, ha='right')

        plt.tight_layout()

        if self.save_plots:
            self._save_plot(title)

        plt.show()
        logger.info(f"Bar chart displayed: {title}")

    def _create_line_chart(self, data: Dict[str, Any], title: str) -> None:
        """
        Create a line chart.

        Args:
            data: Data dictionary with chart data
            title: Chart title
        """
        chart_data = data.get('data', {})

        if not chart_data:
            print("\nNo data to visualize.")
            return

        fig, ax = plt.subplots(figsize=(12, 6))

        keys = sorted(chart_data.keys())
        values = [chart_data[k] for k in keys]

        ax.plot(keys, values, marker='o', linewidth=2, markersize=6,
                color='darkblue', markerfacecolor='lightblue',
                markeredgecolor='darkblue', markeredgewidth=2)

        # Add grid
        ax.grid(True, alpha=0.3, linestyle='--')

        ax.set_xlabel(data.get('xlabel', 'X-Axis'), fontsize=12, fontweight='bold')
        ax.set_ylabel(data.get('ylabel', 'Y-Axis'), fontsize=12, fontweight='bold')
        ax.set_title(title, fontsize=14, fontweight='bold', pad=20)

        # Rotate x-axis labels if needed
        if len(keys) > 15:
            plt.xticks(rotation=45, ha='right')

        plt.tight_layout()

        if self.save_plots:
            self._save_plot(title)

        plt.show()
        logger.info(f"Line chart displayed: {title}")

    def _create_pie_chart(self, data: Dict[str, Any], title: str) -> None:
        """
        Create a pie chart.

        Args:
            data: Data dictionary with chart data
            title: Chart title
        """
        chart_data = data.get('data', {})

        if not chart_data:
            print("\nNo data to visualize.")
            return

        # Display statistics if available
        if 'stats' in data:
            stats = data['stats']
            print(f"\n{title} - Statistics:")
            print(f"  Total: {stats.get('total', 'N/A')}")
            print(f"  Missing: {stats.get('missing', 'N/A')}")
            print(f"  Present: {stats.get('present', 'N/A')}")
            print(f"  Missing Percentage: {stats.get('missing_percentage', 0):.2f}%")

        fig, ax = plt.subplots(figsize=(10, 8))

        labels = list(chart_data.keys())
        sizes = list(chart_data.values())

        # Create color palette
        colors = plt.cm.Set3(range(len(labels)))

        # Create pie chart with percentage labels
        wedges, texts, autotexts = ax.pie(
            sizes,
            labels=labels,
            autopct='%1.1f%%',
            startangle=90,
            colors=colors,
            explode=[0.05] * len(labels),  # Slightly separate slices
            shadow=True
        )

        # Enhance text
        for text in texts:
            text.set_fontsize(11)
            text.set_fontweight('bold')

        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontsize(10)
            autotext.set_fontweight('bold')

        ax.set_title(title, fontsize=14, fontweight='bold', pad=20)

        plt.tight_layout()

        if self.save_plots:
            self._save_plot(title)

        plt.show()
        logger.info(f"Pie chart displayed: {title}")

    def _create_multiline_chart(self, data: Dict[str, Any], title: str) -> None:
        """
        Create a multi-line chart (for language trends over time).

        Args:
            data: Data dictionary with chart data
            title: Chart title
        """
        chart_data = data.get('data', {})

        if not chart_data:
            print("\nNo data to visualize.")
            return

        fig, ax = plt.subplots(figsize=(14, 7))

        # Color palette
        colors = plt.cm.tab10(range(len(chart_data)))

        # Plot each language
        for idx, (language, year_data) in enumerate(chart_data.items()):
            years = sorted(year_data.keys())
            counts = [year_data[year] for year in years]

            ax.plot(years, counts, marker='o', linewidth=2, markersize=5,
                    label=language, color=colors[idx], alpha=0.8)

        ax.set_xlabel(data.get('xlabel', 'Year'), fontsize=12, fontweight='bold')
        ax.set_ylabel(data.get('ylabel', 'Count'), fontsize=12, fontweight='bold')
        ax.set_title(title, fontsize=14, fontweight='bold', pad=20)

        ax.legend(loc='best', fontsize=10, framealpha=0.9)
        ax.grid(True, alpha=0.3, linestyle='--')

        plt.tight_layout()

        if self.save_plots:
            self._save_plot(title)

        plt.show()
        logger.info(f"Multi-line chart displayed: {title}")

    def _save_plot(self, title: str) -> None:
        """
        Save the current plot to disk.

        Args:
            title: Title to use for filename
        """
        import os

        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

        # Sanitize filename
        filename = "".join(c for c in title if c.isalnum() or c in (' ', '-', '_')).rstrip()
        filename = filename.replace(' ', '_') + '.png'

        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        logger.info(f"Plot saved to {filepath}")


class ConsoleVisualizer(Visualizer):
    """
    Simple console-based visualization for environments without GUI.

    This provides a text-based alternative when matplotlib display isn't available.
    """

    def visualize(self, data: Dict[str, Any], title: str) -> None:
        """
        Display data as formatted text in the console.

        Args:
            data: Analysis results
            title: Title for the visualization
        """
        print(f"\n{'=' * 60}")
        print(f"{title}")
        print(f"{'=' * 60}")

        if 'error' in data:
            print(f"Error: {data['error']}")
            return

        chart_data = data.get('data', {})

        if 'stats' in data:
            stats = data['stats']
            print(f"\nStatistics:")
            for key, value in stats.items():
                print(f"  {key}: {value}")

        print(f"\nData:")
        for key, value in chart_data.items():
            if isinstance(value, dict):
                print(f"\n  {key}:")
                for sub_key, sub_value in value.items():
                    print(f"    {sub_key}: {sub_value}")
            else:
                print(f"  {key}: {value}")

        print(f"{'=' * 60}\n")
