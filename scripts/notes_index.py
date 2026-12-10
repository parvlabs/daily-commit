"""List daily markdown notes under notes/ in chronological order."""

from pathlib import Path


def list_notes(notes_dir: Path) -> list[Path]:
    """Return sorted markdown note paths inside notes_dir."""
    if not notes_dir.exists():
        return []
    return sorted(p for p in notes_dir.iterdir() if p.is_file() and p.suffix == ".md")


def main() -> None:
    notes_dir = Path(__file__).resolve().parent.parent / "notes"
    notes = list_notes(notes_dir)
    print(f"Total notes: {len(notes)}")
    for note in notes:
        print(f"- {note.name}")


if __name__ == "__main__":
    main()
