"""Unit tests for scripts/new_note.py."""

from datetime import date
from pathlib import Path
import tempfile
import unittest

from scripts.new_note import create_note


class TestNewNote(unittest.TestCase):
    def test_create_note_creates_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            notes_dir = Path(tmpdir) / "notes"
            path = create_note(notes_dir, target_date=date(2026, 12, 8))
            self.assertTrue(path.exists())
            self.assertEqual(path.read_text(encoding="utf-8"), "# 2026-12-08\n\n- \n")

    def test_create_note_preserves_existing_content(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            notes_dir = Path(tmpdir) / "notes"
            notes_dir.mkdir()
            existing = notes_dir / "2026-12-08.md"
            existing.write_text("# 2026-12-08\n\nCustom note\n", encoding="utf-8")
            path = create_note(notes_dir, target_date=date(2026, 12, 8))
            self.assertEqual(path.read_text(encoding="utf-8"), "# 2026-12-08\n\nCustom note\n")


if __name__ == "__main__":
    unittest.main()
