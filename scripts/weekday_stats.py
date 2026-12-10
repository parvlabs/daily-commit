"""Count logged days grouped by weekday (Monday through Sunday)."""

from datetime import date
from pathlib import Path

from scripts.stats import load_dates

WEEKDAYS = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
]


def count_by_weekday(dates: list[date]) -> dict[str, int]:
    """Return a dict mapping each weekday name to its logged count."""
    counts = {name: 0 for name in WEEKDAYS}
    for d in dates:
        counts[WEEKDAYS[d.weekday()]] += 1
    return counts


def main() -> None:
    log_path = Path(__file__).resolve().parent.parent / "activity.log"
    counts = count_by_weekday(load_dates(log_path))
    for name, total in counts.items():
        print(f"{name:<9} {total}")


if __name__ == "__main__":
    main()
