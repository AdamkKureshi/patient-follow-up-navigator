from datetime import datetime
import unittest

from scheduler import Priority, Slot, recommend


class SchedulerTests(unittest.TestCase):
    def setUp(self):
        self.slots = [
            Slot("a-thu", "A", datetime(2026, 12, 10, 10), 20),
            Slot("b-thu", "B", datetime(2026, 12, 10, 9), 35),
            Slot("b-fri", "B", datetime(2026, 12, 11, 11), 35),
        ]

    def test_expected_recommendations(self):
        cases = [
            ({"2026-12-10", "2026-12-11"}, Priority.SHORTEST, "a-thu"),
            ({"2026-12-10", "2026-12-11"}, Priority.EARLIEST, "b-thu"),
            ({"2026-12-11"}, Priority.SHORTEST, "b-fri"),
        ]
        for days, priority, expected in cases:
            with self.subTest(days=days, priority=priority):
                result = recommend(self.slots, {"A", "B"}, days, priority)
                self.assertIsNotNone(result.recommendation)
                self.assertEqual(result.recommendation.id, expected)

    def test_filters_ineligible_clinics_and_handles_no_match(self):
        result = recommend(self.slots, {"A"}, {"2026-12-11"}, Priority.EARLIEST)
        self.assertEqual(result.eligible, ())
        self.assertIsNone(result.recommendation)

    def test_ties_are_deterministic(self):
        starts_at = datetime(2026, 12, 10, 9)
        slots = [
            Slot("c", "A", starts_at, 30),
            Slot("b", "A", starts_at, 15),
            Slot("a", "A", starts_at, 15),
        ]
        for priority in Priority:
            with self.subTest(priority=priority):
                decision = recommend(slots, {"A"}, {"2026-12-10"}, priority)
                self.assertEqual([slot.id for slot in decision.eligible], ["a", "b", "c"])
