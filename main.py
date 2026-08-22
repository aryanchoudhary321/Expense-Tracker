"""Terminal entry point for the CLI Expense Tracker application."""

from datetime import datetime
import math

import analytics
import storage


def display_menu() -> None:
    """Print the main menu options to the terminal."""
    print("\n=== CLI Expense Tracker ===")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Monthly & Category Summary")
    print("4. Exit")


def prompt_date() -> str:
    """Prompt for a YYYY-MM-DD date, defaulting to today on empty input."""
    today = datetime.now().strftime("%Y-%m-%d")
    while True:
        raw = input(f"Date (YYYY-MM-DD) [{today}]: ").strip()
        if not raw:
            return today
        try:
            parsed = datetime.strptime(raw, "%Y-%m-%d")
            return parsed.strftime("%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")


def prompt_category() -> str:
    """Prompt for a non-empty expense category and normalize it to Title Case."""
    while True:
        raw = input(
            "Category (e.g., Food, Transport, Bills, Shopping, Other): "
        )
        category = " ".join(raw.split()).title()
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


def prompt_month_filter() -> str:
    """Prompt for a YYYY-MM month filter, or empty input for all-time summary."""
    while True:
        raw = input("Month filter (YYYY-MM, or press Enter for all-time): ").strip()
        if not raw:
            return ""
        try:
            parsed = datetime.strptime(raw, "%Y-%m")
            return parsed.strftime("%Y-%m")
        except ValueError:
            print("Invalid format. Please use YYYY-MM or press Enter for all-time.")


def handle_summary() -> None:
    """Display total spending and a category breakdown with an ASCII bar chart."""
    year_month = prompt_month_filter()
    expenses = storage.get_all_expenses()
    if not expenses:
        print("No expenses recorded yet.")
        return

    filtered = analytics.filter_by_month(expenses, year_month)
    if not filtered:
        print(f"No expenses found for {year_month}.")
        return

    summary = analytics.calculate_summary(filtered)
    total = float(summary["total"])
    by_category: dict[str, dict[str, float]] = summary["by_category"]  # type: ignore[assignment]

    label = year_month if year_month else "All-Time"
    print(f"\n=== Summary ({label}) ===")
    print(f"Total Spending: {total:.2f}")

    if not by_category:
        return

    max_bar_width = 25
    rows = []
    for category, stats in by_category.items():
        subtotal = stats["subtotal"]
        percentage = stats["percentage"]
        bar_len = round((percentage / 100.0) * max_bar_width)
        if subtotal > 0 and bar_len == 0:
            bar_len = 1
        rows.append(
            {
                "Category": category,
                "Subtotal": f"{subtotal:.2f}",
                "Share": f"{percentage:.2f}%",
                "Chart": "#" * bar_len,
            }
        )

    cat_w = max(len("Category"), *(len(r["Category"]) for r in rows))
    sub_w = max(len("Subtotal"), *(len(r["Subtotal"]) for r in rows))
    share_w = max(len("Share"), *(len(r["Share"]) for r in rows))

    print()
    print(f"{'Category':<{cat_w}} | {'Subtotal':>{sub_w}} | {'Share':>{share_w}} | Chart")
    print(f"{'-' * cat_w}-+-{'-' * sub_w}-+-{'-' * share_w}-+-{'-' * max_bar_width}")
    for row in rows:
        print(
            f"{row['Category']:<{cat_w}} | "
            f"{row['Subtotal']:>{sub_w}} | "
            f"{row['Share']:>{share_w}} | "
            f"{row['Chart']}"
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
                handle_summary()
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
