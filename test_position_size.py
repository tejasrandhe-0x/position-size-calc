import unittest

from position_size import position_size


class TestPositionSize(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(position_size(10_000, 1, 50.0, 48.0), 50)

    def test_short_side(self):
        self.assertEqual(position_size(10_000, 1, 50.0, 52.0), 50)

    def test_rounds_down(self):
        self.assertEqual(position_size(1_000, 1, 10.0, 9.7), 33)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            position_size(10_000, 1, 0, 48)
        with self.assertRaises(ValueError):
            position_size(10_000, 1, 50, 50)


if __name__ == "__main__":
    unittest.main()
