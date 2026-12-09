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

Check 7-day / monthly summaries, export JSON, validate log, or create today's note:

```bash
python -m scripts.weekly_summary
python -m scripts.monthly_summary
python -m scripts.export_json
python -m scripts.check_log
python -m scripts.streak_badge
python scripts/new_note.py
```

Run tests:

```bash
python -m unittest discover -s tests -v
```
