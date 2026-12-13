"""List all consecutive date runs (streaks) found in activity.log."""

from datetime import date, timedelta
from pathlib import Path

from scripts.stats import load_dates


def compute_runs(dates: list[date]) -> list[tuple[date, date, int]]:
    """Return list of (start_date, end_date, length) for consecutive runs."""
    if not dates:
        return []
    runs: list[tuple[date, date, int]] = []
    start = dates[0]
    prev = dates[0]
    length = 1
    for cur in dates[1:]:
        if cur - prev == timedelta(days=1):
            prev = cur
            length += 1
        else:
            runs.append((start, prev, length))
            start = cur
            prev = cur
            length = 1
    runs.append((start, prev, length))
    return runs


def main() -> None:
    log_path = Path(__file__).resolve().parent.parent / "activity.log"
    runs = compute_runs(load_dates(log_path))
    if not runs:
        print("No logged streaks yet.")
        return
    for start, end, length in runs:
        print(f"{start.isoformat()} -> {end.isoformat()} ({length} day(s))")


if __name__ == "__main__":
    main()
