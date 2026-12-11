"""Search daily markdown notes under notes/ for a case-insensitive keyword."""

from pathlib import Path
import sys

from scripts.notes_index import list_notes


def search_notes(notes_dir: Path, query: str) -> list[tuple[Path, int, str]]:
    """Return list of (note_path, line_number, line_text) matching query."""
    needle = query.strip().lower()
    if not needle:
        return []
    matches: list[tuple[Path, int, str]] = []
    for note in list_notes(notes_dir):
        for lineno, line in enumerate(note.read_text(encoding="utf-8").splitlines(), start=1):
            if needle in line.lower():
                matches.append((note, lineno, line))
    return matches


def main(argv: list[str] | None = None) -> None:
    args = argv if argv is not None else sys.argv[1:]
    if not args:
        print("Usage: python -m scripts.search_notes <query>", file=sys.stderr)
        sys.exit(1)
    notes_dir = Path(__file__).resolve().parent.parent / "notes"
    results = search_notes(notes_dir, " ".join(args))
    for path, lineno, line in results:
        print(f"{path.name}:{lineno}: {line}")


if __name__ == "__main__":
    main()
