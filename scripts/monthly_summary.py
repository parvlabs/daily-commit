"""Summarize activity.log entries for a given year and month."""

from datetime import date
from pathlib import Path

from scripts.stats import load_dates


def count_in_month(dates: list[date], year: int, month: int) -> int:
    """Count logged dates matching the given year and month."""
    return sum(1 for d in dates if d.year == year and d.month == month)


def main() -> None:
    log_path = Path(__file__).resolve().parent.parent / "activity.log"
    dates = load_dates(log_path)
    today = date.today()
    count = count_in_month(dates, today.year, today.month)
    print(f"Active days in {today.year:04d}-{today.month:02d}: {count}")


if __name__ == "__main__":
    main()
