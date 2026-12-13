"""Export activity.log dates as an iCalendar (.ics) all-day event feed."""

from datetime import date, timedelta
from pathlib import Path

from scripts.stats import load_dates


def format_ics(dates: list[date]) -> str:
    """Return an iCalendar string containing one all-day VEVENT per date."""
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//parvlabs//daily-commit//EN",
    ]
    for d in dates:
        start = d.strftime("%Y%m%d")
        end = (d + timedelta(days=1)).strftime("%Y%m%d")
        lines.extend(
            [
                "BEGIN:VEVENT",
                f"UID:{d.isoformat()}@daily-commit",
                f"DTSTART;VALUE=DATE:{start}",
                f"DTEND;VALUE=DATE:{end}",
                "SUMMARY:Daily Commit Logged",
                "END:VEVENT",
            ]
        )
    lines.append("END:VCALENDAR")
    return "\n".join(lines) + "\n"


def main() -> None:
    log_path = Path(__file__).resolve().parent.parent / "activity.log"
    print(format_ics(load_dates(log_path)), end="")


if __name__ == "__main__":
    main()
