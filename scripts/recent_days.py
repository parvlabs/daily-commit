"""Print the most recent N logged dates from activity.log."""

from datetime import date
from pathlib import Path

from scripts.stats import load_dates


def get_recent(dates: list[date], count: int = 7) -> list[date]:
    """Return up to `count` most recent dates in chronological order."""
    if count <= 0:
        return []
    return dates[-count:]


def main() -> None:
    log_path = Path(__file__).resolve().parent.parent / "activity.log"
    recent = get_recent(load_dates(log_path))
    for d in recent:
        print(d.isoformat())


if __name__ == "__main__":
    main()
