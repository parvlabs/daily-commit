"""Unit tests for scripts/streak_badge.py."""

import unittest

from scripts.streak_badge import format_badge


class TestStreakBadge(unittest.TestCase):
    def test_format_badge_zero(self) -> None:
        self.assertIn("0_days-lightgrey", format_badge(0))

    def test_format_badge_single_day(self) -> None:
        self.assertIn("1_day-blue", format_badge(1))

    def test_format_badge_week_or_more(self) -> None:
        self.assertIn("7_days-brightgreen", format_badge(7))


if __name__ == "__main__":
    unittest.main()
