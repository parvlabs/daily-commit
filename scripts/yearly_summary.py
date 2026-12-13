"""Summarize total logged days grouped by calendar year."""

from collections import Counter
from datetime import date
from pathlib import Path

from scripts.stats import load_dates


def count_by_year(dates: list[date]) -> dict[int, int]:
    """Return sorted mapping of year -> logged day count."""
    counts = Counter(d.year for d in dates)
    return dict(sorted(counts.items()))


def main() -> None:
    log_path = Path(__file__).resolve().parent.parent / "activity.log"
    counts = count_by_year(load_dates(log_path))
    if not counts:
        print("No logged entries.")
        return
    for year, total in counts.items():
        print(f"{year}: {total} day(s)")


if __name__ == "__main__":
    main()
