import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ledger import invoice_total, needs_second_approval


class LedgerTests(unittest.TestCase):
    def test_invoice_uses_integer_cents(self):
        self.assertEqual(invoice_total([{"quantity": 3, "unit_cents": 1299}, {"quantity": 2, "unit_cents": 50}]), 3997)

    def test_negative_values_are_rejected(self):
        with self.assertRaises(ValueError):
            invoice_total([{"quantity": -1, "unit_cents": 10}])

    def test_approval_boundary(self):
        self.assertFalse(needs_second_approval(249999))
        self.assertTrue(needs_second_approval(250000))
