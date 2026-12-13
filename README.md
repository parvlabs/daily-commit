# daily-commit

A daily activity log repository to track consistent daily progress, notes, and small utilities.

## Structure

- `activity.log` — Chronological log of active dates (`YYYY-MM-DD`).
- `notes/` — Daily notes and reflections.
- `scripts/` — Small helper scripts (e.g., streak & activity stats).
- `CHANGELOG.md` — Summary of repository updates.

## Quick Stats

Run the stats script to check total logged days and current streak:

```bash
python scripts/stats.py
```

Log today's date automatically:

```bash
python scripts/log_today.py
```

Check summaries, export data, validate log, or manage notes:

```bash
python -m scripts.cli --help
python -m scripts.cli stats
python -m scripts.cli milestones
python -m scripts.cli history
python -m scripts.cli recent
python -m scripts.cli yearly
python -m scripts.cli ics
python -m scripts.cli repair
python -m scripts.cli markdown
python -m scripts.search_notes <query>
python -m scripts.weekly_summary
python -m scripts.monthly_summary
python -m scripts.weekday_stats
python -m scripts.calendar_view
python -m scripts.gap_finder
python -m scripts.export_json
python -m scripts.export_csv
python -m scripts.check_log
python -m scripts.streak_badge
python -m scripts.notes_index
python scripts/new_note.py
```

Run tests:

```bash
python -m unittest discover -s tests -v
```
