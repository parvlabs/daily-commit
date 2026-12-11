"""Unit tests for scripts/export_markdown.py."""

from datetime import date
import unittest

from scripts.export_markdown import render_markdown


class TestExportMarkdown(unittest.TestCase):
    def test_render_markdown_with_dates(self) -> None:
        md = render_markdown([date(2026, 12, 10), date(2026, 12, 11)])
        self.assertIn("| Total logged days | 2 |", md)
        self.assertIn("| Current streak | 2 day(s) |", md)
        self.assertIn("| Latest entry | 2026-12-11 |", md)

    def test_render_markdown_empty(self) -> None:
        md = render_markdown([])
        self.assertIn("| Total logged days | 0 |", md)
        self.assertNotIn("Latest entry", md)


if __name__ == "__main__":
    unittest.main()
