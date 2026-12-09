"""Unit tests for scripts/monthly_summary.py."""

from datetime import date
import unittest

from scripts.monthly_summary import count_in_month


class TestMonthlySummary(unittest.TestCase):
    def test_count_in_month_filters_correctly(self) -> None:
        dates = [
            date(2026, 11, 30),
            date(2026, 12, 1),
            date(2026, 12, 9),
        ]
        self.assertEqual(count_in_month(dates, 2026, 12), 2)
        self.assertEqual(count_in_month(dates, 2026, 11), 1)
        self.assertEqual(count_in_month(dates, 2026, 10), 0)


if __name__ == "__main__":
    unittest.main()
