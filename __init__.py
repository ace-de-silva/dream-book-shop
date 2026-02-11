"""
Dream Book Shop - Data Analysis Application

A professional CLI application for analyzing book metadata with SOLID design principles.
"""

__version__ = "1.0.0"
__author__ = "Senior Software Architect"
__description__ = "CLI data analysis application for Dream Book Shop"

from .models import Book
from .interfaces import DataProvider, AnalysisStrategy, Visualizer, UserInterface

__all__ = [
    "Book",
    "DataProvider",
    "AnalysisStrategy",
    "Visualizer",
    "UserInterface",
]
