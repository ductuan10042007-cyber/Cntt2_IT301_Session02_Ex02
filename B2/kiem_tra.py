import unittest
from bao_cao import total_revenue, count_big_orders, COMPLEXITY


class TestBaoCao(unittest.TestCase):

    def setUp(self):
        self.orders = [
            {"code": "DH2001", "amount": 120000},
            {"code": "DH2002", "amount": 560000},
            {"code": "DH2003", "amount": 500000},
            {"code": "DH2004", "amount": 89000},
            {"code": "DH2005", "amount": 1250000}
        ]

    def test_total_revenue(self):
        self.assertEqual(total_revenue(self.orders), (2519000, 7))

    def test_count_big_orders(self):
        self.assertEqual(
            count_big_orders(self.orders, 500000),
            (3, 10)
        )

    def test_step_count_minimum(self):
        small = [
            {"code": f"DH{i}", "amount": 100000}
            for i in range(1000)
        ]

        self.assertEqual(
            count_big_orders(small, 500000),
            (0, 1002)
        )

    def test_step_count_maximum(self):
        big = [
            {"code": f"DH{i}", "amount": 600000}
            for i in range(1000)
        ]

        self.assertEqual(
            count_big_orders(big, 500000),
            (1000, 2002)
        )

    def test_complexity(self):
        self.assertEqual(
            COMPLEXITY,
            {
                "total_revenue": "O(n)",
                "count_big_orders": "O(n)"
            }
        )


if __name__ == "__main__":
    unittest.main()