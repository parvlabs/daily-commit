"""Unit tests for scripts/check_log.py."""

from pathlib import Path
import tempfile
import unittest

from scripts.check_log import validate_log


class TestCheckLog(unittest.TestCase):
    def test_valid_log(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = Path(tmpdir) / "activity.log"
            log_file.write_text("2026-12-07\n2026-12-08\n2026-12-09\n", encoding="utf-8")
            self.assertEqual(validate_log(log_file), [])

    def test_detects_duplicate_and_unsorted(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = Path(tmpdir) / "activity.log"
            log_file.write_text("2026-12-09\n2026-12-08\n2026-12-08\n", encoding="utf-8")
            errors = validate_log(log_file)
            self.assertEqual(len(errors), 2)

    def test_detects_invalid_date(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = Path(tmpdir) / "activity.log"
            log_file.write_text("not-a-date\n", encoding="utf-8")
            errors = validate_log(log_file)
            self.assertEqual(len(errors), 1)


if __name__ == "__main__":
    unittest.main()
