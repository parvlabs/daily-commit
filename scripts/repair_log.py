"""Sort and deduplicate valid ISO dates in activity.log."""

from pathlib import Path

from scripts.stats import load_dates


def repair_log(log_path: Path) -> int:
    """Rewrite log_path with sorted unique ISO dates. Returns entry count."""
    dates = load_dates(log_path)
    content = "".join(f"{d.isoformat()}\n" for d in dates)
    log_path.write_text(content, encoding="utf-8")
    return len(dates)


def main() -> None:
    log_path = Path(__file__).resolve().parent.parent / "activity.log"
    count = repair_log(log_path)
    print(f"Repaired activity.log ({count} unique entries)")


if __name__ == "__main__":
    main()
