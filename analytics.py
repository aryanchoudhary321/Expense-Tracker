"""Analytics utilities for filtering and summarizing expense records."""

from datetime import datetime
import math


def _parse_amount(raw_amount: object) -> float:
    """Safely convert a raw amount value to a finite float, defaulting to 0.0."""
    try:
        value = float(raw_amount)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return 0.0
    return value if math.isfinite(value) else 0.0


def _normalize_year_month(year_month: str) -> str:
    """Normalize a year-month filter string to YYYY-MM when possible."""
    cleaned = year_month.strip()
    if len(cleaned) == 7 and cleaned[2] == "-":
        # Support MM-YYYY input by converting to YYYY-MM.
        try:
            return datetime.strptime(cleaned, "%m-%Y").strftime("%Y-%m")
        except ValueError:
            return cleaned
    return cleaned


def _extract_year_month(date_str: str) -> str:
    """Extract YYYY-MM from YYYY-MM-DD or DD-MM-YYYY date strings."""
    cleaned = date_str.strip()
    for fmt in ("%Y-%m-%d", "%d-%m-%Y"):
        try:
            return datetime.strptime(cleaned, fmt).strftime("%Y-%m")
        except ValueError:
            continue
    return ""


def filter_by_month(
    expenses: list[dict[str, str]],
    year_month: str,
) -> list[dict[str, str]]:
    """Filter expenses matching the given YYYY-MM month, or return all if empty."""
    if not year_month or not year_month.strip():
        return list(expenses)

    target = _normalize_year_month(year_month)
    filtered: list[dict[str, str]] = []

    for expense in expenses:
        date_str = str(expense.get("Date", "")).strip()
        if date_str.startswith(target) or _extract_year_month(date_str) == target:
            filtered.append(expense)

    return filtered


def calculate_summary(expenses: list[dict[str, str]]) -> dict[str, object]:
    """Calculate total spending and sorted per-category subtotals and shares."""
    category_totals: dict[str, float] = {}
    total = 0.0

    for expense in expenses:
        amount = _parse_amount(expense.get("Amount", 0))
        category = " ".join(str(expense.get("Category", "")).split()).title() or "Uncategorized"
        category_totals[category] = category_totals.get(category, 0.0) + amount
        total += amount

    sorted_categories = sorted(
        category_totals.items(),
        key=lambda item: item[1],
        reverse=True,
    )

    by_category: dict[str, dict[str, float]] = {}
    for category, subtotal in sorted_categories:
        percentage = (subtotal / total * 100.0) if total > 0 else 0.0
        by_category[category] = {
            "subtotal": round(subtotal, 2),
            "percentage": round(percentage, 2),
        }

    return {
        "total": round(total, 2),
        "by_category": by_category,
    }
