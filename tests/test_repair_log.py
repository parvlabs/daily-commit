"""Unit tests for scripts/repair_log.py."""

from pathlib import Path
import tempfile
import unittest

from scripts.repair_log import repair_log


class TestRepairLog(unittest.TestCase):
    def test_repair_log_sorts_and_deduplicates(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            log_file = Path(tmpdir) / "activity.log"
            log_file.write_text("2026-12-13\n\n2026-12-11\n2026-12-13\n", encoding="utf-8")
            count = repair_log(log_file)
            self.assertEqual(count, 2)
            self.assertEqual(log_file.read_text(encoding="utf-8"), "2026-12-11\n2026-12-13\n")


if __name__ == "__main__":
    unittest.main()
