"""Export activity.log dates and weekday names as CSV."""

import csv
from datetime import date
import io
from pathlib import Path

from scripts.stats import load_dates


def format_csv(dates: list[date]) -> str:
    """Return CSV string with columns date,weekday."""
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(["date", "weekday"])
    for d in dates:
        writer.writerow([d.isoformat(), d.strftime("%A")])
    return buf.getvalue()


def main() -> None:
    log_path = Path(__file__).resolve().parent.parent / "activity.log"
    print(format_csv(load_dates(log_path)), end="")


if __name__ == "__main__":
    main()
