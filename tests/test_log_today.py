"""Unit tests for scripts/log_today.py."""

from datetime import date
from pathlib import Path
import tempfile
import unittest

from scripts.log_today import log_today


class TestLogToday(unittest.TestCase):
    def test_creates_log_when_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = Path(tmpdir) / "activity.log"
            added = log_today(log_file, today=date(2026, 12, 8))
            self.assertTrue(added)
            self.assertEqual(log_file.read_text(encoding="utf-8"), "2026-12-08\n")

    def test_skips_duplicate_entry(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = Path(tmpdir) / "activity.log"
            log_file.write_text("2026-12-08\n", encoding="utf-8")
            added = log_today(log_file, today=date(2026, 12, 8))
            self.assertFalse(added)
            self.assertEqual(log_file.read_text(encoding="utf-8"), "2026-12-08\n")


if __name__ == "__main__":
    unittest.main()
