"""Unit tests for scripts/weekday_stats.py."""

from datetime import date
import unittest

from scripts.weekday_stats import count_by_weekday


class TestWeekdayStats(unittest.TestCase):
    def test_count_by_weekday(self) -> None:
        dates = [date(2026, 12, 7), date(2026, 12, 10), date(2026, 12, 14)]  # Mon, Thu, Mon
        counts = count_by_weekday(dates)
        self.assertEqual(counts["Monday"], 2)
        self.assertEqual(counts["Thursday"], 1)
        self.assertEqual(counts["Sunday"], 0)


if __name__ == "__main__":
    unittest.main()
