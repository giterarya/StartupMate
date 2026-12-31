
from datetime import datetime


VALID_EVENT_TYPES = {
    "view_product",
    "add_to_cart",
    "purchase"
}

REQUIRED_FIELDS = {
    "event_id",
    "event_type",
    "event_time",
    "user_id",
    "product_id",
    "quantity",
    "unit_price",
    "total_amount",
    "city"
}


def validate_event(event):
    """Validate an incoming ShopStream event."""

    if not isinstance(event, dict):
        return False, "Event must be a dictionary"

    missing_fields = REQUIRED_FIELDS - event.keys()

    if missing_fields:
        return False, f"Missing fields: {missing_fields}"

    if event["event_type"] not in VALID_EVENT_TYPES:
        return False, "Invalid event type"

    try:
        datetime.fromisoformat(event["event_time"])
    except (ValueError, TypeError):
        return False, "Invalid event timestamp"

    if not isinstance(event["quantity"], int) or isinstance(event["quantity"], bool):
        return False, "Quantity must be an integer"

    if not isinstance(event["unit_price"], (int, float)) or isinstance(event["unit_price"], bool):
        return False, "Unit price must be numeric"

    if not isinstance(event["total_amount"], (int, float)) or isinstance(event["total_amount"], bool):
        return False, "Total amount must be numeric"

    if event["quantity"] < 0:
        return False, "Quantity cannot be negative"

    if event["unit_price"] < 0 or event["total_amount"] < 0:
        return False, "Prices and amounts cannot be negative"

    if event["event_type"] == "purchase":
        if event["quantity"] <= 0:
            return False, "Purchase quantity must be positive"

        expected_amount = event["quantity"] * event["unit_price"]

        if abs(event["total_amount"] - expected_amount) > 0.01:
            return False, "Purchase total does not match quantity × unit price"

    elif event["total_amount"] != 0:
        return False, "Non-purchase events must have zero total amount"

    return True, "Valid event"
