"""Terminal entry point for the CLI Expense Tracker application."""

from datetime import datetime
import math

import storage


def display_menu() -> None:
    """Print the main menu options to the terminal."""
    print("\n=== CLI Expense Tracker ===")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Monthly & Category Summary")
    print("4. Exit")


def prompt_date() -> str:
    """Prompt for a DD-MM-YYYY date, defaulting to today on empty input."""
    today = datetime.now().strftime("%d-%m-%Y")
    while True:
        raw = input(f"Date (DD-MM-YYYY) [{today}]: ").strip()
        if not raw:
            return today
        try:
            parsed = datetime.strptime(raw, "%d-%m-%Y")
            return parsed.strftime("%d-%m-%Y")
        except ValueError:
            print("Invalid date format. Please use DD-MM-YYYY.")


def prompt_category() -> str:
    """Prompt for a non-empty expense category."""
    while True:
        category = input(
            "Category (e.g., Food, Transport, Bills, Shopping, Other): "
        ).strip()
        if category:
            return category
        print("Category cannot be empty.")


def prompt_amount() -> float:
    """Prompt for and validate a positive numeric expense amount."""
    while True:
        raw = input("Amount: ").strip()
        try:
            amount = float(raw)
        except ValueError:
            print("Invalid amount. Please enter a positive number.")
            continue

        if math.isfinite(amount) and amount > 0:
            return amount
        print("Amount must be greater than zero.")


def handle_add_expense() -> None:
    """Collect expense details from the user and persist them."""
    date = prompt_date()
    category = prompt_category()
    amount = prompt_amount()
    description = input("Description: ").strip()

    storage.add_expense(date, category, f"{amount:.2f}", description)
    print(f"Expense added: {date} | {category} | {amount:.2f} | {description}")


def format_amount(raw_amount: str) -> str:
    """Format an amount string to two decimal places when numeric."""
    try:
        return f"{float(raw_amount):.2f}"
    except (TypeError, ValueError):
        return raw_amount


def handle_view_expenses() -> None:
    """Fetch and print all recorded expenses in an aligned terminal table."""
    expenses = storage.get_all_expenses()
    if not expenses:
        print("No expenses recorded yet.")
        return

    rows = [
        {
            "Date": item.get("Date", ""),
            "Category": item.get("Category", ""),
            "Amount": format_amount(item.get("Amount", "")),
            "Description": item.get("Description", ""),
        }
        for item in expenses
    ]

    headers = ["Date", "Category", "Amount", "Description"]
    widths = {
        col: max(len(col), *(len(row[col]) for row in rows))
        for col in headers
    }

    header_line = (
        f"{'Date':<{widths['Date']}} | "
        f"{'Category':<{widths['Category']}} | "
        f"{'Amount':>{widths['Amount']}} | "
        f"{'Description':<{widths['Description']}}"
    )
    separator = "-+-".join("-" * widths[col] for col in headers)

    print()
    print(header_line)
    print(separator)
    for row in rows:
        print(
            f"{row['Date']:<{widths['Date']}} | "
            f"{row['Category']:<{widths['Category']}} | "
            f"{row['Amount']:>{widths['Amount']}} | "
            f"{row['Description']:<{widths['Description']}}"
        )


def main() -> None:
    """Run the interactive terminal menu loop."""
    while True:
        display_menu()
        try:
            choice = input("Select an option (1-4): ").strip()
            if choice == "1":
                handle_add_expense()
            elif choice == "2":
                handle_view_expenses()
            elif choice == "3":
                print("Coming soon...")
            elif choice == "4":
                print("Exiting CLI Expense Tracker. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number from 1 to 4.")
        except (EOFError, KeyboardInterrupt):
            print("\nExiting CLI Expense Tracker. Goodbye!")
            break


if __name__ == "__main__":
    main()
