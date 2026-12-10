"""Find missed dates between the earliest and latest logged dates."""

from datetime import date, timedelta
from pathlib import Path

from scripts.stats import load_dates


def find_gaps(dates: list[date]) -> list[date]:
    """Return sorted list of missing dates between the first and last entry."""
    if len(dates) < 2:
        return []
    logged = set(dates)
    gaps: list[date] = []
    cur = dates[0] + timedelta(days=1)
    while cur < dates[-1]:
        if cur not in logged:
            gaps.append(cur)
        cur += timedelta(days=1)
    return gaps


def main() -> None:
    log_path = Path(__file__).resolve().parent.parent / "activity.log"
    gaps = find_gaps(load_dates(log_path))
    if not gaps:
        print("No missed days!")
    else:
        print(f"Missed {len(gaps)} day(s):")
        for d in gaps:
            print(f"- {d.isoformat()}")


if __name__ == "__main__":
    main()
