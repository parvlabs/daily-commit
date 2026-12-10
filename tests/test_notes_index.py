"""Unit tests for scripts/notes_index.py."""

from pathlib import Path
import tempfile
import unittest

from scripts.notes_index import list_notes


class TestNotesIndex(unittest.TestCase):
    def test_list_notes_sorted_markdown_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            notes_dir = Path(tmpdir)
            (notes_dir / "2026-12-10.md").write_text("# 10", encoding="utf-8")
            (notes_dir / "2026-12-08.md").write_text("# 08", encoding="utf-8")
            (notes_dir / "ignore.txt").write_text("x", encoding="utf-8")
            names = [p.name for p in list_notes(notes_dir)]
            self.assertEqual(names, ["2026-12-08.md", "2026-12-10.md"])

    def test_list_notes_missing_dir(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            self.assertEqual(list_notes(Path(tmpdir) / "missing"), [])


if __name__ == "__main__":
    unittest.main()
