"""Render a monthly ASCII calendar marking logged days with brackets."""

import calendar
from datetime import date
from pathlib import Path

from scripts.stats import load_dates


def render_month(dates: list[date], year: int, month: int) -> str:
    """Return a formatted ASCII calendar for year/month highlighting logged days."""
    logged_days = {d.day for d in dates if d.year == year and d.month == month}
    header = f"{calendar.month_name[month]} {year}"
    lines = [header, "Mo  Tu  We  Th  Fr  Sa  Su"]
    for week in calendar.monthcalendar(year, month):
        cells: list[str] = []
        for day in week:
            if day == 0:
                cells.append("    ")
            elif day in logged_days:
                cells.append(f"[{day:2d}]")
            else:
                cells.append(f" {day:2d} ")
        lines.append("".join(cells).rstrip())
    return "\n".join(lines)


def main() -> None:
    log_path = Path(__file__).resolve().parent.parent / "activity.log"
    dates = load_dates(log_path)
    today = date.today()
    print(render_month(dates, today.year, today.month))


if __name__ == "__main__":
    main()
