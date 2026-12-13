"""Unit tests for scripts/recent_days.py."""

from datetime import date
import unittest

from scripts.recent_days import get_recent


class TestRecentDays(unittest.TestCase):
    def test_get_recent_limits_count(self) -> None:
        dates = [date(2026, 12, d) for d in range(1, 11)]
        self.assertEqual(get_recent(dates, 3), [date(2026, 12, 8), date(2026, 12, 9), date(2026, 12, 10)])

    def test_get_recent_zero_or_negative(self) -> None:
        self.assertEqual(get_recent([date(2026, 12, 13)], 0), [])


if __name__ == "__main__":
    unittest.main()
