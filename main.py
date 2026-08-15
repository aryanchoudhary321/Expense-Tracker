"""Terminal entry point for the CLI Expense Tracker application."""


def display_menu() -> None:
    """Print the main menu options to the terminal."""
    print("\n=== CLI Expense Tracker ===")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Monthly & Category Summary")
    print("4. Exit")


def main() -> None:
    """Run the interactive terminal menu loop."""
    placeholder_options = {"1", "2", "3"}

    while True:
        display_menu()
        try:
            choice = input("Select an option (1-4): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting CLI Expense Tracker. Goodbye!")
            break

        if choice in placeholder_options:
            print("Coming soon...")
        elif choice == "4":
            print("Exiting CLI Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 4.")


if __name__ == "__main__":
    main()
