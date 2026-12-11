"""Unit tests for scripts/streak_milestones.py."""

import unittest

from scripts.streak_milestones import next_milestone


class TestStreakMilestones(unittest.TestCase):
    def test_next_milestone_before_first(self) -> None:
        self.assertEqual(next_milestone(0), (7, 7))
        self.assertEqual(next_milestone(6), (7, 1))

    def test_next_milestone_exact_hit_advances(self) -> None:
        self.assertEqual(next_milestone(7), (14, 7))

    def test_all_milestones_reached(self) -> None:
        self.assertIsNone(next_milestone(365))


if __name__ == "__main__":
    unittest.main()
