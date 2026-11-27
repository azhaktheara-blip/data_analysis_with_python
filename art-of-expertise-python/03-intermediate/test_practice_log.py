from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from solution.practice_log import PracticeEntry, load_entries, save_entries, total_minutes


class PracticeLogTests(unittest.TestCase):
    def test_missing_file_means_empty_log(self):
        with TemporaryDirectory() as folder:
            self.assertEqual(load_entries(Path(folder) / "practice.json"), [])

    def test_entries_round_trip_through_json(self):
        entries = [PracticeEntry("Café study", 15), PracticeEntry("Functions", 25)]
        with TemporaryDirectory() as folder:
            path = Path(folder) / "practice.json"
            save_entries(path, entries)
            self.assertEqual(load_entries(path), entries)

    def test_invalid_minutes_are_rejected(self):
        for minutes in (0, -2, True, 1.5, "25"):
            with self.subTest(minutes=minutes):
                with self.assertRaises(ValueError):
                    PracticeEntry("Lists", minutes)

    def test_missing_json_field_is_rejected(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "practice.json"
            path.write_text('[{"topic": "Loops"}]', encoding="utf-8")
            with self.assertRaises(ValueError):
                load_entries(path)

    def test_total_adds_all_entries(self):
        entries = [PracticeEntry("Loops", 15), PracticeEntry("JSON", 25)]
        self.assertEqual(total_minutes(entries), 40)


if __name__ == "__main__":
    unittest.main()
