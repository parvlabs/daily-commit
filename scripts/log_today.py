"""Append today's ISO date to activity.log if it is not already logged."""

from datetime import date
from pathlib import Path


def log_today(log_path: Path, today: date | None = None) -> bool:
    """Append today's date to log_path. Returns True if a new entry was added."""
    target = (today or date.today()).isoformat()
    existing = log_path.read_text(encoding="utf-8").splitlines() if log_path.exists() else []
    entries = [line.strip() for line in existing if line.strip()]
    if target in entries:
        return False
    entries.append(target)
    log_path.write_text("\n".join(entries) + "\n", encoding="utf-8")
    return True


def main() -> None:
    log_path = Path(__file__).resolve().parent.parent / "activity.log"
    if log_today(log_path):
        print(f"Logged {date.today().isoformat()} to activity.log")
    else:
        print(f"{date.today().isoformat()} is already logged")


if __name__ == "__main__":
    main()
