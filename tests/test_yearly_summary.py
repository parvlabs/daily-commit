"""Unit tests for scripts/yearly_summary.py."""

from datetime import date
import unittest

from scripts.yearly_summary import count_by_year


class TestYearlySummary(unittest.TestCase):
    def test_count_by_year(self) -> None:
        dates = [date(2025, 12, 31), date(2026, 1, 1), date(2026, 12, 13)]
        self.assertEqual(count_by_year(dates), {2025: 1, 2026: 2})

    def test_count_by_year_empty(self) -> None:
        self.assertEqual(count_by_year([]), {})


if __name__ == "__main__":
    unittest.main()
