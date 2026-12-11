"""Show upcoming streak milestones and days remaining."""

from pathlib import Path

from scripts.stats import current_streak, load_dates

MILESTONES = [7, 14, 30, 60, 100, 180, 365]


def next_milestone(streak: int, milestones: list[int] | None = None) -> tuple[int, int] | None:
    """Return (target_days, remaining_days) for the next milestone, or None."""
    targets = milestones or MILESTONES
    for target in targets:
        if streak < target:
            return (target, target - streak)
    return None


def main() -> None:
    log_path = Path(__file__).resolve().parent.parent / "activity.log"
    streak = current_streak(load_dates(log_path))
    print(f"Current streak: {streak} day(s)")
    nxt = next_milestone(streak)
    if nxt is None:
        print("All milestones reached!")
    else:
        target, remaining = nxt
        print(f"Next milestone: {target} days ({remaining} day(s) remaining)")


if __name__ == "__main__":
    main()
