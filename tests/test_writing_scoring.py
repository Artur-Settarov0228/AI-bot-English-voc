import unittest
from src.modules.writing.scoring import round_ielts_band


class TestIELTSBandRounding(unittest.TestCase):
    def test_rounding_down(self):
        # < 0.25 -> pastki butun son
        self.assertEqual(round_ielts_band(6.125), 6.0)
        self.assertEqual(round_ielts_band(6.0), 6.0)
        self.assertEqual(round_ielts_band(7.2), 7.0)

    def test_rounding_to_half(self):
        # 0.25 <= fraction < 0.75 -> .5
        self.assertEqual(round_ielts_band(6.25), 6.5)
        self.assertEqual(round_ielts_band(6.375), 6.5)
        self.assertEqual(round_ielts_band(6.5), 6.5)
        self.assertEqual(round_ielts_band(6.625), 6.5)
        self.assertEqual(round_ielts_band(7.4), 7.5)

    def test_rounding_up(self):
        # >= 0.75 -> keyingi butun son
        self.assertEqual(round_ielts_band(6.75), 7.0)
        self.assertEqual(round_ielts_band(6.875), 7.0)
        self.assertEqual(round_ielts_band(7.9), 8.0)
        self.assertEqual(round_ielts_band(8.75), 9.0)


if __name__ == "__main__":
    unittest.main()
