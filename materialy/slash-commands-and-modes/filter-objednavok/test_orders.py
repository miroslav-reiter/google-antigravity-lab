import unittest
from datetime import date
from orders import filter_orders

ORDERS = [
    {"id": "P-001", "date": "2026-11-07", "status": "completed"},
    {"id": "P-002", "date": "2026-12-08", "status": "cancelled"},
    {"id": "P-003", "date": "2026-12-10", "status": "completed"},
]

class FilterTest(unittest.TestCase):
    def test_status(self):
        self.assertEqual(["P-001", "P-003"], [o["id"] for o in filter_orders(ORDERS, status="completed")])
    def test_date(self):
        self.assertEqual(["P-002", "P-003"], [o["id"] for o in filter_orders(ORDERS, start=date(2026,12,1))])
    def test_combined(self):
        self.assertEqual(["P-003"], [o["id"] for o in filter_orders(ORDERS, status="completed", start=date(2026,12,1))])

if __name__ == "__main__":
    unittest.main()
