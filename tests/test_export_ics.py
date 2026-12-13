"""Unit tests for scripts/export_ics.py."""

from datetime import date
import unittest

from scripts.export_ics import format_ics


class TestExportIcs(unittest.TestCase):
    def test_format_ics_contains_vevent(self) -> None:
        ics = format_ics([date(2026, 12, 13)])
        self.assertIn("BEGIN:VCALENDAR", ics)
        self.assertIn("DTSTART;VALUE=DATE:20261213", ics)
        self.assertIn("DTEND;VALUE=DATE:20261214", ics)
        self.assertIn("END:VCALENDAR", ics)

    def test_format_ics_empty(self) -> None:
        ics = format_ics([])
        self.assertNotIn("BEGIN:VEVENT", ics)


if __name__ == "__main__":
    unittest.main()
