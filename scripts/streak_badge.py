"""Generate a Shields.io markdown badge for the current streak."""

from pathlib import Path

from scripts.stats import current_streak, load_dates


def format_badge(streak: int) -> str:
    """Return a markdown badge string for the given streak count."""
    label = "daily_streak"
    unit = "day" if streak == 1 else "days"
    color = "brightgreen" if streak >= 7 else "blue" if streak > 0 else "lightgrey"
    url = f"https://img.shields.io/badge/{label}-{streak}_{unit}-{color}"
    return f"![Daily Streak]({url})"


def main() -> None:
    log_path = Path(__file__).resolve().parent.parent / "activity.log"
    streak = current_streak(load_dates(log_path))
    print(format_badge(streak))


if __name__ == "__main__":
    main()
