"""The data model and file operations for the practice log."""

from dataclasses import asdict, dataclass
import json
from pathlib import Path
from tempfile import NamedTemporaryFile


@dataclass(frozen=True)
class PracticeEntry:
    topic: str
    minutes: int

    def __post_init__(self) -> None:
        if not isinstance(self.topic, str) or not self.topic.strip():
            raise ValueError("Topic must contain text.")
        if type(self.minutes) is not int or self.minutes <= 0:
            raise ValueError("Minutes must be a positive integer.")


def load_entries(path: Path) -> list[PracticeEntry]:
    """Load valid entries from JSON, or return an empty list for a missing file."""
    try:
        contents = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return []

    rows = json.loads(contents)
    if not isinstance(rows, list):
        raise ValueError("The log must contain a JSON list.")

    entries = []
    for number, row in enumerate(rows, start=1):
        if not isinstance(row, dict) or row.keys() != {"topic", "minutes"}:
            raise ValueError(f"Entry {number} must contain a topic and minutes.")
        try:
            entries.append(PracticeEntry(row["topic"], row["minutes"]))
        except ValueError as error:
            raise ValueError(f"Entry {number}: {error}") from error
    return entries


def save_entries(path: Path, entries: list[PracticeEntry]) -> None:
    """Write the entries as a JSON list of dictionaries."""
    rows = [asdict(entry) for entry in entries]
    contents = json.dumps(rows, ensure_ascii=False, indent=2) + "\n"

    # Write beside the log so replacing it uses the same filesystem.
    temporary_file = NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=path.parent, delete=False
    )
    temporary_path = Path(temporary_file.name)
    try:
        with temporary_file:
            temporary_file.write(contents)
        temporary_path.replace(path)
    finally:
        temporary_path.unlink(missing_ok=True)


def total_minutes(entries: list[PracticeEntry]) -> int:
    """Return the sum of the minutes recorded in the log."""
    return sum(entry.minutes for entry in entries)
