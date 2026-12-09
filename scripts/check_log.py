"""Validate activity.log for ISO-8601 format, sorted order, and uniqueness."""

from datetime import date
from pathlib import Path
import sys


def validate_log(log_path: Path) -> list[str]:
    """Return a list of validation error messages (empty if valid)."""
    if not log_path.exists():
        return [f"Missing log file: {log_path}"]

    errors: list[str] = []
    seen: set[date] = set()
    previous: date | None = None

    for idx, raw_line in enumerate(log_path.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw_line.strip()
        if not line:
            continue
        try:
            current = date.fromisoformat(line)
        except ValueError:
            errors.append(f"Line {idx}: invalid ISO date {line!r}")
            continue

        if current in seen:
            errors.append(f"Line {idx}: duplicate date {line}")
        seen.add(current)

        if previous is not None and current < previous:
            errors.append(f"Line {idx}: {line} is out of chronological order")
        previous = current

    return errors


def main() -> None:
    log_path = Path(__file__).resolve().parent.parent / "activity.log"
    errors = validate_log(log_path)
    if errors:
        for err in errors:
            print(err, file=sys.stderr)
        sys.exit(1)
    print("activity.log is valid")


if __name__ == "__main__":
    main()
