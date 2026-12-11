"""Compute total logged days and current streak from activity.log."""

from datetime import date, timedelta
from pathlib import Path


def load_dates(log_path: Path) -> list[date]:
    """Read unique sorted dates from activity.log."""
    if not log_path.exists():
        return []
    dates: set[date] = set()
    for raw_line in log_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line:
            continue
        dates.add(date.fromisoformat(line))
    return sorted(dates)


def current_streak(dates: list[date]) -> int:
    """Return the consecutive day streak ending at the latest logged date."""
    if not dates:
        return 0
    streak = 1
    for i in range(len(dates) - 1, 0, -1):
        if dates[i] - dates[i - 1] == timedelta(days=1):
            streak += 1
        else:
            break
    return streak


def longest_streak(dates: list[date]) -> int:
    """Return the longest consecutive day streak across all logged dates."""
    if not dates:
        return 0
    best = 1
    run = 1
    for i in range(1, len(dates)):
        if dates[i] - dates[i - 1] == timedelta(days=1):
            run += 1
            best = max(best, run)
        else:
            run = 1
    return best


def span_days(dates: list[date]) -> int:
    """Return inclusive number of days from first to latest logged date."""
    if not dates:
        return 0
    return (dates[-1] - dates[0]).days + 1


def completion_rate(dates: list[date]) -> float:
    """Return percentage (0.0-100.0) of logged days over the total span."""
    total_span = span_days(dates)
    if total_span == 0:
        return 0.0
    return round((len(dates) / total_span) * 100.0, 2)


def main() -> None:
    log_path = Path(__file__).resolve().parent.parent / "activity.log"
    dates = load_dates(log_path)
    print(f"Total logged days: {len(dates)}")
    if dates:
        print(f"First entry:       {dates[0].isoformat()}")
        print(f"Latest entry:      {dates[-1].isoformat()}")
        print(f"Span:              {span_days(dates)} day(s)")
        print(f"Completion rate:   {completion_rate(dates):.2f}%")
        print(f"Current streak:    {current_streak(dates)} day(s)")
        print(f"Longest streak:    {longest_streak(dates)} day(s)")


if __name__ == "__main__":
    main()
