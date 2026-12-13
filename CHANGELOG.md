# Changelog

## 2026-12-13

- Added `notes/2026-12-13.md` for daily notes.
- Added `scripts/streak_history.py`, `scripts/recent_days.py`, `scripts/export_ics.py`, `scripts/yearly_summary.py`, and `scripts/repair_log.py` with unit tests.
- Registered `history`, `recent`, `ics`, `yearly`, and `repair` in `scripts/cli.py`.

## 2026-12-11

- Added `notes/2026-12-11.md` and `completion_rate()` in `scripts/stats.py`.
- Added `scripts/streak_milestones.py`, `scripts/export_markdown.py`, `scripts/search_notes.py`, and `scripts/cli.py` with unit tests.
- Added MIT `LICENSE` and updated `README.md` with CLI usage.

## 2026-12-10

- Logged `2026-12-10` in `activity.log` and added `notes/2026-12-10.md`.
- Added `scripts/gap_finder.py`, `scripts/calendar_view.py`, `scripts/export_csv.py`, `scripts/weekday_stats.py`, and `scripts/notes_index.py` with unit tests.
- Added `span_days()` to `scripts/stats.py` and `pyproject.toml` metadata.

## 2026-12-09

- Logged `2026-12-09` in `activity.log` and added `notes/2026-12-09.md`.
- Added package markers (`scripts/__init__.py`, `tests/__init__.py`).
- Added `scripts/monthly_summary.py`, `scripts/export_json.py`, `scripts/check_log.py`, and `scripts/streak_badge.py`.
- Added unit tests for all new scripts and log validation in CI.

## 2026-12-08

- Logged `2026-12-08` in `activity.log` and added `notes/2026-12-08.md`.
- Added `longest_streak()` to `scripts/stats.py`.
- Added `scripts/weekly_summary.py` and `scripts/new_note.py`.
- Added unit tests for `log_today.py`, `weekly_summary.py`, `new_note.py`, and `longest_streak()`.
- Added GitHub Actions workflow `.github/workflows/tests.yml`.

## 2026-12-07

- Logged daily entry in `activity.log`.
- Expanded `README.md` with project structure and usage instructions.
- Added `.gitignore` for Python, editor, and OS files.
- Added `notes/2026-12-07.md` for daily notes.
- Added `scripts/stats.py` to summarize logged days and streak.
- Added `scripts/log_today.py` to append today's date idempotently.
- Added unit tests in `tests/test_stats.py` and guidelines in `CONTRIBUTING.md`.
