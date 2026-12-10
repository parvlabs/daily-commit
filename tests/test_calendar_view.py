"""Unit tests for scripts/calendar_view.py."""

from datetime import date
import unittest

from scripts.calendar_view import render_month


class TestCalendarView(unittest.TestCase):
    def test_render_month_marks_logged_days(self) -> None:
        output = render_month([date(2026, 12, 5), date(2026, 12, 10)], 2026, 12)
        self.assertIn("December 2026", output)
        self.assertIn("[ 5]", output)
        self.assertIn("[10]", output)
        self.assertNotIn("[ 6]", output)


if __name__ == "__main__":
    unittest.main()
