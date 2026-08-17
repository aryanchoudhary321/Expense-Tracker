"""CSV persistence utilities for the CLI Expense Tracker."""

import csv
import os

DEFAULT_FILENAME = "expenses.csv"
HEADERS = ["Date", "Category", "Amount", "Description"]


def init_storage(filename: str = DEFAULT_FILENAME) -> None:
    """Create the CSV file with headers if it does not exist or is empty."""
    if os.path.exists(filename) and os.path.getsize(filename) > 0:
        return

    parent_dir = os.path.dirname(filename)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)

    with open(filename, mode="w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(HEADERS)


def add_expense(
    date: str,
    category: str,
    amount: float | str,
    description: str,
    filename: str = DEFAULT_FILENAME,
) -> None:
    """Ensure storage exists and append a new expense row to the CSV file."""
    init_storage(filename)

    with open(filename, mode="a", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow([date, category, amount, description])


def get_all_expenses(filename: str = DEFAULT_FILENAME) -> list[dict[str, str]]:
    """Return all recorded expenses as a list of dictionaries."""
    init_storage(filename)

    expenses: list[dict[str, str]] = []
    with open(filename, mode="r", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        if not reader.fieldnames:
            return expenses

        for row in reader:
            cleaned = {
                header: "" if row.get(header) is None else str(row.get(header))
                for header in HEADERS
            }
            if any(cleaned.values()):
                expenses.append(cleaned)

    return expenses
