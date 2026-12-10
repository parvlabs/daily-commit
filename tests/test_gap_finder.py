"""Unit tests for scripts/gap_finder.py."""

from datetime import date
import unittest

from scripts.gap_finder import find_gaps


class TestGapFinder(unittest.TestCase):
    def test_no_gaps(self) -> None:
        dates = [date(2026, 12, 8), date(2026, 12, 9), date(2026, 12, 10)]
        self.assertEqual(find_gaps(dates), [])

    def test_finds_missing_days(self) -> None:
        dates = [date(2026, 12, 5), date(2026, 12, 8)]
        self.assertEqual(find_gaps(dates), [date(2026, 12, 6), date(2026, 12, 7)])

    def test_single_or_empty(self) -> None:
        self.assertEqual(find_gaps([]), [])
        self.assertEqual(find_gaps([date(2026, 12, 10)]), [])


if __name__ == "__main__":
    unittest.main()
