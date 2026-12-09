"""Unit tests for scripts/export_json.py."""

from pathlib import Path
import tempfile
import unittest

from scripts.export_json import build_summary


class TestExportJson(unittest.TestCase):
    def test_build_summary_with_entries(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = Path(tmpdir) / "activity.log"
            log_file.write_text("2026-12-08\n2026-12-09\n", encoding="utf-8")
            summary = build_summary(log_file)
            self.assertEqual(summary["total_days"], 2)
            self.assertEqual(summary["latest_entry"], "2026-12-09")
            self.assertEqual(summary["current_streak"], 2)
            self.assertEqual(summary["longest_streak"], 2)
            self.assertEqual(summary["dates"], ["2026-12-08", "2026-12-09"])

    def test_build_summary_empty(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            summary = build_summary(Path(tmpdir) / "missing.log")
            self.assertEqual(summary["total_days"], 0)
            self.assertIsNone(summary["latest_entry"])
            self.assertEqual(summary["dates"], [])


if __name__ == "__main__":
    unittest.main()
