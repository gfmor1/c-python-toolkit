import unittest
from pathlib import Path

from athlete_analytics.search import find_by_name_fuzzy, find_by_name_exact
from athlete_analytics.utils import load_athletes_from_file, save_athletes_to_file


class TestSearch(unittest.TestCase):
    def setUp(self):
        self.athletes = [
            type("A", (), {"name": "Emmanuel Zhou"})(),
            type("A", (), {"name": "Sidney Crosby"})(),
            type("A", (), {"name": "Sven Johansson"})(),
        ]

    def test_exact_case_insensitive(self):
        m = find_by_name_exact(self.athletes, "  emmanuel   zhou  ")
        self.assertEqual(len(m), 1)
        self.assertEqual(m[0].name, "Emmanuel Zhou")

    def test_fuzzy_partial(self):
        m = find_by_name_fuzzy(self.athletes, "cros")
        self.assertEqual(len(m), 1)
        self.assertEqual(m[0].name, "Sidney Crosby")


class TestRoundTrip(unittest.TestCase):
    def test_save_then_load_roundtrip(self):
        # Use the provided sample data, write to temp file, reload
        here = Path(__file__).resolve().parent
        sample = (here.parent / "data" / "athletes.txt").as_posix()
        athletes = load_athletes_from_file(sample)

        tmp = here / "_tmp_athletes.txt"
        try:
            save_athletes_to_file(athletes, tmp.as_posix())
            athletes2 = load_athletes_from_file(tmp.as_posix())
            self.assertEqual(len(athletes), len(athletes2))
        finally:
            if tmp.exists():
                tmp.unlink()


if __name__ == "__main__":
    unittest.main()
