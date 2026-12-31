
import unittest
from processing.validator import validate_event


class TestShopStreamValidator(unittest.TestCase):

    def setUp(self):
        self.valid_event = {
            "event_id": "test-001",
            "event_type": "purchase",
            "event_time": "2026-12-31T10:47:10+00:00",
            "user_id": "user_101",
            "product_id": "product_101",
            "quantity": 2,
            "unit_price": 999,
            "total_amount": 1998,
            "city": "Mumbai"
        }

    def test_valid_purchase(self):
        valid, message = validate_event(self.valid_event)
        self.assertTrue(valid)

    def test_invalid_event_type(self):
        self.valid_event["event_type"] = "refund"
        valid, message = validate_event(self.valid_event)
        self.assertFalse(valid)

    def test_missing_required_field(self):
        del self.valid_event["user_id"]
        valid, message = validate_event(self.valid_event)
        self.assertFalse(valid)

    def test_negative_quantity(self):
        self.valid_event["quantity"] = -2
        valid, message = validate_event(self.valid_event)
        self.assertFalse(valid)

    def test_incorrect_purchase_amount(self):
        self.valid_event["total_amount"] = 100
        valid, message = validate_event(self.valid_event)
        self.assertFalse(valid)

    def test_invalid_timestamp(self):
        self.valid_event["event_time"] = "invalid-date"
        valid, message = validate_event(self.valid_event)
        self.assertFalse(valid)

    def test_non_purchase_amount(self):
        self.valid_event["event_type"] = "view_product"
        self.valid_event["quantity"] = 0
        self.valid_event["total_amount"] = 100
        valid, message = validate_event(self.valid_event)
        self.assertFalse(valid)


if __name__ == "__main__":
    unittest.main()
