"""Unit tests for scripts/weekly_summary.py."""

from datetime import date
import unittest

from scripts.weekly_summary import count_last_days


class TestWeeklySummary(unittest.TestCase):
    def test_count_last_days_window(self) -> None:
        dates = [
            date(2026, 12, 1),  # outside 7-day window ending 2026-12-08
            date(2026, 12, 2),  # start of 7-day window
            date(2026, 12, 5),
            date(2026, 12, 8),
        ]
        self.assertEqual(count_last_days(dates, reference=date(2026, 12, 8)), 3)

    def test_count_last_days_empty(self) -> None:
        self.assertEqual(count_last_days([], reference=date(2026, 12, 8)), 0)


if __name__ == "__main__":
    unittest.main()
