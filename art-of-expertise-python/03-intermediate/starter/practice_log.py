"""The data model and file operations for the practice log."""

from dataclasses import asdict, dataclass
import json
from pathlib import Path


@dataclass(frozen=True)
class PracticeEntry:
    topic: str
    minutes: int

    def __post_init__(self) -> None:
        # TODO: Raise ValueError for a blank or non-string topic and for invalid minutes.
        raise NotImplementedError("Validate the entry")


def load_entries(path: Path) -> list[PracticeEntry]:
    """Load valid entries from JSON, or return an empty list for a missing file."""
    # TODO: Read the file, handle FileNotFoundError, and check the JSON structure.
    raise NotImplementedError("Load entries from the JSON file")


def save_entries(path: Path, entries: list[PracticeEntry]) -> None:
    """Write the entries as a JSON list of dictionaries."""
    # TODO: Use asdict on each entry, then serialize the list and write it to path.
    raise NotImplementedError("Save entries to the JSON file")


def total_minutes(entries: list[PracticeEntry]) -> int:
    """Return the sum of the minutes recorded in the log."""
    # TODO: Add the minutes for every entry. An empty list has a total of zero.
    raise NotImplementedError("Add the practice minutes")
