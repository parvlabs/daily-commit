"""Export activity.log summary as a Markdown report."""

from datetime import date
from pathlib import Path

from scripts.stats import completion_rate, current_streak, load_dates, longest_streak


def render_markdown(dates: list[date]) -> str:
    """Return a Markdown summary table for the given sorted dates."""
    lines = [
        "# Daily Commit Summary",
        "",
        "| Metric | Value |",
        "| --- | --- |",
        f"| Total logged days | {len(dates)} |",
        f"| Current streak | {current_streak(dates)} day(s) |",
        f"| Longest streak | {longest_streak(dates)} day(s) |",
        f"| Completion rate | {completion_rate(dates):.2f}% |",
    ]
    if dates:
        lines.append(f"| First entry | {dates[0].isoformat()} |")
        lines.append(f"| Latest entry | {dates[-1].isoformat()} |")
    return "\n".join(lines) + "\n"


def main() -> None:
    log_path = Path(__file__).resolve().parent.parent / "activity.log"
    print(render_markdown(load_dates(log_path)), end="")


if __name__ == "__main__":
    main()
