"""Unit tests for scripts/stats.py."""

from datetime import date
from pathlib import Path
import tempfile
import unittest

from scripts.stats import completion_rate, current_streak, load_dates, longest_streak, span_days


class TestStats(unittest.TestCase):
    def test_current_streak_empty(self) -> None:
        self.assertEqual(current_streak([]), 0)

    def test_current_streak_consecutive(self) -> None:
        dates = [date(2026, 12, 5), date(2026, 12, 6), date(2026, 12, 7)]
        self.assertEqual(current_streak(dates), 3)

    def test_current_streak_with_gap(self) -> None:
        dates = [date(2026, 12, 1), date(2026, 12, 6), date(2026, 12, 7)]
        self.assertEqual(current_streak(dates), 2)

    def test_longest_streak_empty(self) -> None:
        self.assertEqual(longest_streak([]), 0)

    def test_longest_streak_with_multiple_runs(self) -> None:
        dates = [
            date(2026, 12, 1),
            date(2026, 12, 2),
            date(2026, 12, 3),
            date(2026, 12, 6),
            date(2026, 12, 7),
        ]
        self.assertEqual(longest_streak(dates), 3)

    def test_load_dates_deduplicates_and_sorts(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = Path(tmpdir) / "activity.log"
            log_file.write_text("2026-12-07\n\n2026-12-05\n2026-12-07\n", encoding="utf-8")
            self.assertEqual(load_dates(log_file), [date(2026, 12, 5), date(2026, 12, 7)])

    def test_span_days(self) -> None:
        self.assertEqual(span_days([]), 0)
        self.assertEqual(span_days([date(2026, 12, 5), date(2026, 12, 10)]), 6)

    def test_completion_rate(self) -> None:
        self.assertEqual(completion_rate([]), 0.0)
        self.assertEqual(completion_rate([date(2026, 12, 5), date(2026, 12, 6)]), 100.0)
        self.assertEqual(completion_rate([date(2026, 12, 5), date(2026, 12, 8)]), 50.0)


if __name__ == "__main__":
    unittest.main()
