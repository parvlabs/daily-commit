"""Export activity.log summary statistics as JSON."""

import json
from pathlib import Path

from scripts.stats import current_streak, load_dates, longest_streak


def build_summary(log_path: Path) -> dict[str, object]:
    """Build a JSON-serializable summary dictionary from activity.log."""
    dates = load_dates(log_path)
    return {
        "total_days": len(dates),
        "latest_entry": dates[-1].isoformat() if dates else None,
        "current_streak": current_streak(dates),
        "longest_streak": longest_streak(dates),
        "dates": [d.isoformat() for d in dates],
    }


def main() -> None:
    log_path = Path(__file__).resolve().parent.parent / "activity.log"
    print(json.dumps(build_summary(log_path), indent=2))


if __name__ == "__main__":
    main()
