"""
Unit tests for the visualizer module.

This module tests visualization components.
"""

import pytest
from unittest.mock import Mock, patch, MagicMock
from visualizer import MatplotlibVisualizer, ConsoleVisualizer
from interfaces import Visualizer


class TestConsoleVisualizer:
    """Test suite for ConsoleVisualizer."""

    def test_implements_visualizer_interface(self):
        """Test that ConsoleVisualizer implements Visualizer interface."""
        viz = ConsoleVisualizer()
        assert isinstance(viz, Visualizer)

    def test_visualize_displays_data(self, capsys):
        """Test that visualize displays data to console."""
        viz = ConsoleVisualizer()
        data = {
            'type': 'bar',
            'data': {'Category A': 10, 'Category B': 20}
        }

        viz.visualize(data, "Test Chart")

        captured = capsys.readouterr()
        assert "Test Chart" in captured.out
        assert "Category A" in captured.out
        assert "Category B" in captured.out

    def test_visualize_displays_error(self, capsys):
        """Test that visualize displays errors properly."""
        viz = ConsoleVisualizer()
        data = {'error': 'Test error message'}

        viz.visualize(data, "Error Chart")

        captured = capsys.readouterr()
        assert "error" in captured.out.lower()
        assert "Test error message" in captured.out

    def test_visualize_displays_stats(self, capsys):
        """Test that visualize displays statistics when present."""
        viz = ConsoleVisualizer()
        data = {
            'type': 'pie',
            'data': {'Present': 80, 'Missing': 20},
            'stats': {
                'total': 100,
                'missing': 20,
                'present': 80
            }
        }

        viz.visualize(data, "Stats Chart")

        captured = capsys.readouterr()
        assert "Statistics" in captured.out
        assert "total" in captured.out


class TestMatplotlibVisualizer:
    """Test suite for MatplotlibVisualizer."""

    def test_implements_visualizer_interface(self):
        """Test that MatplotlibVisualizer implements Visualizer interface."""
        viz = MatplotlibVisualizer()
        assert isinstance(viz, Visualizer)

    def test_initialization_with_defaults(self):
        """Test that visualizer initializes with default parameters."""
        viz = MatplotlibVisualizer()
        assert viz.save_plots is False
        assert viz.output_dir == "./plots"

    def test_initialization_with_custom_params(self):
        """Test that visualizer accepts custom parameters."""
        viz = MatplotlibVisualizer(save_plots=True, output_dir="/custom/path")
        assert viz.save_plots is True
        assert viz.output_dir == "/custom/path"

    @patch('matplotlib.pyplot.show')
    @patch('matplotlib.pyplot.subplots')
    def test_visualize_bar_chart(self, mock_subplots, mock_show):
        """Test that bar chart visualization is created."""
        # Setup mocks
        mock_fig = MagicMock()
        mock_ax = MagicMock()
        mock_subplots.return_value = (mock_fig, mock_ax)

        viz = MatplotlibVisualizer()
        data = {
            'type': 'bar',
            'data': {'Author A': 5, 'Author B': 3},
            'xlabel': 'Author',
            'ylabel': 'Count'
        }

        viz.visualize(data, "Test Bar Chart")

        # Verify that chart was created
        mock_subplots.assert_called_once()
        mock_ax.bar.assert_called_once()
        mock_show.assert_called_once()

    @patch('matplotlib.pyplot.show')
    @patch('matplotlib.pyplot.subplots')
    def test_visualize_line_chart(self, mock_subplots, mock_show):
        """Test that line chart visualization is created."""
        mock_fig = MagicMock()
        mock_ax = MagicMock()
        mock_subplots.return_value = (mock_fig, mock_ax)

        viz = MatplotlibVisualizer()
        data = {
            'type': 'line',
            'data': {2020: 10, 2021: 15, 2022: 20},
            'xlabel': 'Year',
            'ylabel': 'Publications'
        }

        viz.visualize(data, "Test Line Chart")

        mock_subplots.assert_called_once()
        mock_ax.plot.assert_called_once()
        mock_show.assert_called_once()

    @patch('matplotlib.pyplot.show')
    @patch('matplotlib.pyplot.subplots')
    def test_visualize_pie_chart(self, mock_subplots, mock_show):
        """Test that pie chart visualization is created."""
        mock_fig = MagicMock()
        mock_ax = MagicMock()
        mock_subplots.return_value = (mock_fig, mock_ax)
        mock_ax.pie.return_value = ([], [], [])

        viz = MatplotlibVisualizer()
        data = {
            'type': 'pie',
            'data': {'English': 70, 'Spanish': 30}
        }

        viz.visualize(data, "Test Pie Chart")

        mock_subplots.assert_called_once()
        mock_ax.pie.assert_called_once()
        mock_show.assert_called_once()

    @patch('matplotlib.pyplot.show')
    @patch('matplotlib.pyplot.subplots')
    def test_visualize_multiline_chart(self, mock_subplots, mock_show):
        """Test that multiline chart visualization is created."""
        mock_fig = MagicMock()
        mock_ax = MagicMock()
        mock_subplots.return_value = (mock_fig, mock_ax)

        viz = MatplotlibVisualizer()
        data = {
            'type': 'multiline',
            'data': {
                'English': {2020: 10, 2021: 15},
                'Spanish': {2020: 5, 2021: 8}
            }
        }

        viz.visualize(data, "Test Multiline Chart")

        mock_subplots.assert_called_once()
        # Should call plot for each language
        assert mock_ax.plot.call_count == 2
        mock_show.assert_called_once()

    @patch('matplotlib.pyplot.show')
    def test_visualize_handles_error_data(self, mock_show, capsys):
        """Test that visualize handles error data properly."""
        viz = MatplotlibVisualizer()
        data = {'error': 'Test error'}

        viz.visualize(data, "Error Chart")

        # Should not call show for error data
        mock_show.assert_not_called()

        # Should print error message
        captured = capsys.readouterr()
        assert "Error" in captured.out

    @patch('matplotlib.pyplot.show')
    @patch('matplotlib.pyplot.subplots')
    def test_visualize_handles_empty_data(self, mock_subplots, mock_show, capsys):
        """Test that visualize handles empty data."""
        mock_fig = MagicMock()
        mock_ax = MagicMock()
        mock_subplots.return_value = (mock_fig, mock_ax)

        viz = MatplotlibVisualizer()
        data = {
            'type': 'bar',
            'data': {}
        }

        viz.visualize(data, "Empty Chart")

        captured = capsys.readouterr()
        assert "No data" in captured.out
        mock_show.assert_not_called()

    @patch('matplotlib.pyplot.savefig')
    @patch('matplotlib.pyplot.show')
    @patch('matplotlib.pyplot.subplots')
    @patch('os.path.exists')
    @patch('os.makedirs')
    def test_save_plot_creates_directory(self, mock_makedirs, mock_exists,
                                         mock_subplots, mock_show, mock_savefig):
        """Test that save_plot creates output directory if needed."""
        mock_exists.return_value = False
        mock_fig = MagicMock()
        mock_ax = MagicMock()
        mock_subplots.return_value = (mock_fig, mock_ax)

        viz = MatplotlibVisualizer(save_plots=True, output_dir="./test_plots")
        data = {
            'type': 'bar',
            'data': {'A': 1}
        }

        viz.visualize(data, "Test Chart")

        mock_makedirs.assert_called_once_with("./test_plots")
        mock_savefig.assert_called_once()
