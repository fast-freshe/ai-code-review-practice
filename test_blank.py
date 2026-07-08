import unittest
from blank import can_withdraw, format_money

class TestBlankFunctions(unittest.TestCase):
    def test_can_withdraw_valid(self):
        # Normal withdrawal within balance limits
        self.assertTrue(can_withdraw(100, 50))
        # Zero withdrawal
        self.assertTrue(can_withdraw(100, 0))

    def test_can_withdraw_full_balance(self):
        # Full balance withdrawal must be allowed
        self.assertTrue(can_withdraw(100, 100))
        self.assertTrue(can_withdraw(0.01, 0.01))

    def test_can_withdraw_overdraw(self):
        # Overdrawing must not be allowed
        self.assertFalse(can_withdraw(100, 150))
        self.assertFalse(can_withdraw(0, 1))

    def test_can_withdraw_negative_amount(self):
        # Negative amount withdrawals must be rejected
        self.assertFalse(can_withdraw(100, -50))
        self.assertFalse(can_withdraw(100, -0.01))
        self.assertFalse(can_withdraw(-100, -50))

    def test_can_withdraw_negative_balance(self):
        # Withdrawing from negative balance
        self.assertFalse(can_withdraw(-50, 10))
        self.assertFalse(can_withdraw(-50, 0))

    def test_format_money_normal(self):
        self.assertEqual(format_money(10.5, "USD"), "USD 10.50")
        self.assertEqual(format_money(10, "EUR"), "EUR 10.00")

    def test_format_money_rounding(self):
        # Rounding to 2 decimal places
        self.assertEqual(format_money(10.556, "GBP"), "GBP 10.56")
        self.assertEqual(format_money(10.554, "GBP"), "GBP 10.55")

    def test_format_money_negative_and_zero(self):
        self.assertEqual(format_money(0, "JPY"), "JPY 0.00")
        self.assertEqual(format_money(-5.25, "CAD"), "CAD -5.25")
    #my custom test
    def test_can_withdraw_zero_balance_zero_amount(self):
        self.assertTrue(can_withdraw(0, 0))

    def test_format_money_empty_currency(self):
        self.assertEqual(format_money(10, ""), " 10.00")

if __name__ == '__main__':
    unittest.main()
