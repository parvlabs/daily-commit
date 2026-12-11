"""Unit tests for scripts/search_notes.py."""

from pathlib import Path
import tempfile
import unittest

from scripts.search_notes import search_notes


class TestSearchNotes(unittest.TestCase):
    def test_search_notes_case_insensitive(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            notes_dir = Path(tmpdir)
            (notes_dir / "2026-12-10.md").write_text("# 2026-12-10\nAdded Gap Finder\n", encoding="utf-8")
            (notes_dir / "2026-12-11.md").write_text("# 2026-12-11\nAdded CLI\n", encoding="utf-8")
            hits = search_notes(notes_dir, "gap")
            self.assertEqual(len(hits), 1)
            self.assertEqual(hits[0][0].name, "2026-12-10.md")
            self.assertEqual(hits[0][1], 2)

    def test_search_notes_empty_query(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            self.assertEqual(search_notes(Path(tmpdir), "  "), [])


if __name__ == "__main__":
    unittest.main()
