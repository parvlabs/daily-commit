"""Create a daily markdown note file under notes/ if it does not already exist."""

from datetime import date
from pathlib import Path


def create_note(notes_dir: Path, target_date: date | None = None) -> Path:
    """Create notes_dir/YYYY-MM-DD.md if missing and return its path."""
    day = (target_date or date.today()).isoformat()
    notes_dir.mkdir(parents=True, exist_ok=True)
    note_path = notes_dir / f"{day}.md"
    if not note_path.exists():
        note_path.write_text(f"# {day}\n\n- \n", encoding="utf-8")
    return note_path


def main() -> None:
    notes_dir = Path(__file__).resolve().parent.parent / "notes"
    path = create_note(notes_dir)
    print(f"Note ready: {path}")


if __name__ == "__main__":
    main()
