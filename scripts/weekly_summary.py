"""Summarize activity.log entries over the trailing 7-day window."""

from datetime import date, timedelta
from pathlib import Path

from scripts.stats import load_dates


def count_last_days(dates: list[date], reference: date | None = None, days: int = 7) -> int:
    """Count logged dates within the inclusive trailing window of `days` days."""
    end = reference or date.today()
    start = end - timedelta(days=days - 1)
    return sum(1 for d in dates if start <= d <= end)


def main() -> None:
    log_path = Path(__file__).resolve().parent.parent / "activity.log"
    dates = load_dates(log_path)
    active = count_last_days(dates)
    print(f"Active days in last 7 days: {active}/7")


if __name__ == "__main__":
    main()
