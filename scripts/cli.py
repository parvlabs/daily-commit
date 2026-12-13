"""Unified CLI entrypoint for daily-commit helper scripts."""

import sys
from typing import Callable

from scripts import (
    calendar_view,
    check_log,
    export_csv,
    export_ics,
    export_json,
    export_markdown,
    gap_finder,
    log_today,
    monthly_summary,
    new_note,
    notes_index,
    recent_days,
    repair_log,
    stats,
    streak_badge,
    streak_history,
    streak_milestones,
    weekday_stats,
    weekly_summary,
    yearly_summary,
)

COMMANDS: dict[str, Callable[[], None]] = {
    "stats": stats.main,
    "log": log_today.main,
    "weekly": weekly_summary.main,
    "monthly": monthly_summary.main,
    "yearly": yearly_summary.main,
    "weekday": weekday_stats.main,
    "recent": recent_days.main,
    "calendar": calendar_view.main,
    "gaps": gap_finder.main,
    "history": streak_history.main,
    "milestones": streak_milestones.main,
    "badge": streak_badge.main,
    "check": check_log.main,
    "repair": repair_log.main,
    "json": export_json.main,
    "csv": export_csv.main,
    "ics": export_ics.main,
    "markdown": export_markdown.main,
    "notes": notes_index.main,
    "new-note": new_note.main,
}


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print("Available commands: " + ", ".join(sorted(COMMANDS)))
        return 0
    cmd = args[0]
    handler = COMMANDS.get(cmd)
    if handler is None:
        print(f"Unknown command: {cmd}", file=sys.stderr)
        print("Available commands: " + ", ".join(sorted(COMMANDS)), file=sys.stderr)
        return 1
    handler()
    return 0


if __name__ == "__main__":
    sys.exit(main())
