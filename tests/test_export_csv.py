"""Unit tests for scripts/export_csv.py."""

from datetime import date
import unittest

from scripts.export_csv import format_csv


class TestExportCsv(unittest.TestCase):
    def test_format_csv_rows(self) -> None:
        result = format_csv([date(2026, 12, 9), date(2026, 12, 10)])
        self.assertEqual(
            result,
            "date,weekday\n2026-12-09,Wednesday\n2026-12-10,Thursday\n",
        )

    def test_format_csv_empty(self) -> None:
        self.assertEqual(format_csv([]), "date,weekday\n")


if __name__ == "__main__":
    unittest.main()
