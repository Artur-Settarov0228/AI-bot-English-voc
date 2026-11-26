import unittest
from datetime import datetime, timezone
from src.modules.vocabulary.srs import SM2Algorithm


class TestSM2Algorithm(unittest.TestCase):
    def test_first_repetition_good(self):
        result = SM2Algorithm.calculate(
            rating=3,  # Good
            current_ease_factor=2.5,
            repetitions=0,
            interval_days=1,
            lapses=0,
        )
        self.assertEqual(result.repetitions, 1)
        self.assertEqual(result.interval_days, 1)
        self.assertEqual(result.lapses, 0)
        self.assertGreaterEqual(result.ease_factor, 2.5)

    def test_second_repetition_good(self):
        result = SM2Algorithm.calculate(
            rating=3,  # Good
            current_ease_factor=2.5,
            repetitions=1,
            interval_days=1,
            lapses=0,
        )
        self.assertEqual(result.repetitions, 2)
        self.assertEqual(result.interval_days, 6)

    def test_third_repetition_easy(self):
        result = SM2Algorithm.calculate(
            rating=4,  # Easy
            current_ease_factor=2.5,
            repetitions=2,
            interval_days=6,
            lapses=0,
        )
        self.assertEqual(result.repetitions, 3)
        self.assertGreater(result.interval_days, 6)
        self.assertGreater(result.ease_factor, 2.5)

    def test_lapse_again(self):
        result = SM2Algorithm.calculate(
            rating=1,  # Again (eslay olmadi)
            current_ease_factor=2.5,
            repetitions=5,
            interval_days=30,
            lapses=1,
        )
        self.assertEqual(result.repetitions, 0)
        self.assertEqual(result.interval_days, 1)
        self.assertEqual(result.lapses, 2)
        self.assertLess(result.ease_factor, 2.5)


if __name__ == "__main__":
    unittest.main()
