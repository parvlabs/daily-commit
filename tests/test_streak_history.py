"""Unit tests for scripts/streak_history.py."""

from datetime import date
import unittest

from scripts.streak_history import compute_runs


class TestStreakHistory(unittest.TestCase):
    def test_empty(self) -> None:
        self.assertEqual(compute_runs([]), [])

    def test_multiple_runs(self) -> None:
        dates = [
            date(2026, 12, 1),
            date(2026, 12, 2),
            date(2026, 12, 5),
            date(2026, 12, 6),
            date(2026, 12, 7),
        ]
        self.assertEqual(
            compute_runs(dates),
            [
                (date(2026, 12, 1), date(2026, 12, 2), 2),
                (date(2026, 12, 5), date(2026, 12, 7), 3),
            ],
        )


if __name__ == "__main__":
    unittest.main()
