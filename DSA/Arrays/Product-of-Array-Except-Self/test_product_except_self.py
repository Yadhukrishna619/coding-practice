import unittest

from product_except_self import product_except_self


class TestProductExceptSelf(unittest.TestCase):

    def test_positive_numbers(self):
        self.assertEqual(
            product_except_self([1, 2, 3, 4]),
            [24, 12, 8, 6]
        )

    def test_negative_numbers(self):
        self.assertEqual(
            product_except_self([-1, 2, -3, 4]),
            [-24, 12, -8, 6]
        )

    def test_single_zero(self):
        self.assertEqual(
            product_except_self([1, 2, 0, 4]),
            [0, 0, 8, 0]
        )

    def test_multiple_zeros(self):
        self.assertEqual(
            product_except_self([0, 2, 0, 4]),
            [0, 0, 0, 0]
        )

    def test_two_elements(self):
        self.assertEqual(
            product_except_self([3, 5]),
            [5, 3]
        )

    def test_repeated_elements(self):
        self.assertEqual(
            product_except_self([2, 2, 2, 2]),
            [8, 8, 8, 8]
        )

    def test_empty_input(self):
        with self.assertRaises(ValueError):
            product_except_self([])

    def test_single_element(self):
        with self.assertRaises(ValueError):
            product_except_self([5])


if __name__ == "__main__":
    unittest.main()