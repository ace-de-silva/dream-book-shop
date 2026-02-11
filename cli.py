"""
Command-Line Interface for the Dream Book Shop application.

This module provides the user interface, separated from business logic
(Single Responsibility Principle).
"""

from typing import List
import logging

from interfaces import UserInterface


logger = logging.getLogger(__name__)


class CommandLineInterface(UserInterface):
    """
    Console-based user interface.

    This class handles all user interaction through the command line,
    keeping UI logic separate from analysis and data logic.
    """

    def display_menu(self, options: List[str]) -> int:
        """
        Display a menu and get user selection.

        Args:
            options: List of menu options

        Returns:
            Index of selected option (0-based)

        Raises:
            ValueError: If user input is invalid
        """
        print("\n" + "=" * 60)
        print("DREAM BOOK SHOP - Data Analysis Menu")
        print("=" * 60)

        for idx, option in enumerate(options, 1):
            print(f"{idx}. {option}")

        print(f"{len(options) + 1}. Exit")
        print("=" * 60)

        while True:
            try:
                choice = input("\nSelect an option (number): ").strip()
                choice_num = int(choice)

                if 1 <= choice_num <= len(options) + 1:
                    return choice_num - 1  # Convert to 0-based index
                else:
                    print(f"Invalid choice. Please enter a number between 1 and {len(options) + 1}.")

            except ValueError:
                print("Invalid input. Please enter a number.")
            except KeyboardInterrupt:
                print("\n\nExiting...")
                return len(options)  # Return exit option

    def display_message(self, message: str) -> None:
        """
        Display a message to the user.

        Args:
            message: Message to display
        """
        print(message)

    def get_input(self, prompt: str) -> str:
        """
        Get input from the user.

        Args:
            prompt: Prompt to display

        Returns:
            User input string
        """
        return input(prompt).strip()

    def display_header(self) -> None:
        """Display application header."""
        header = """
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║          DREAM BOOK SHOP - Data Analysis Tool           ║
║                                                          ║
║  A professional CLI application for analyzing book data  ║
║           Built with SOLID design principles            ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
        """
        print(header)

    def display_loading(self, message: str = "Loading...") -> None:
        """
        Display a loading message.

        Args:
            message: Loading message to display
        """
        print(f"\n{message}", end="", flush=True)

    def display_success(self, message: str) -> None:
        """
        Display a success message.

        Args:
            message: Success message to display
        """
        print(f"\n[SUCCESS] {message}")

    def display_error(self, message: str) -> None:
        """
        Display an error message.

        Args:
            message: Error message to display
        """
        print(f"\n[ERROR] {message}")

    def confirm_action(self, prompt: str) -> bool:
        """
        Ask user for confirmation.

        Args:
            prompt: Confirmation prompt

        Returns:
            True if user confirms, False otherwise
        """
        while True:
            response = input(f"{prompt} (y/n): ").strip().lower()
            if response in ['y', 'yes']:
                return True
            elif response in ['n', 'no']:
                return False
            else:
                print("Please enter 'y' or 'n'.")

    def wait_for_user(self) -> None:
        """Wait for user to press Enter."""
        input("\nPress Enter to continue...")
