
import unittest

from risk_management import calculate_position_size
from indicators import calculate_sma


class TradingTests(unittest.TestCase):

    def test_position_size(self):
        result = calculate_position_size(
            10000, 1, 100, 95
        )
        self.assertEqual(result, 20)

    def test_sma(self):
        result = calculate_sma([10, 20, 30], 3)
        self.assertEqual(result, 20)

    def test_invalid_period(self):
        with self.assertRaises(ValueError):
            calculate_sma([10, 20], 0)


if __name__ == "__main__":
    unittest.main()
