"""Shopping cart totals."""


def subtotal(items):
    """Sum of price * quantity over every item."""
    total = 0
    for item in items:
        total += item["price"] * item["quantity"]
    return total


def apply_discount(amount, percent):
    """Reduce amount by percent."""
    return amount - amount * percent / 100


def total_with_shipping(items, shipping):
    """Subtotal plus a flat shipping fee."""
    return subtotal(items) + shipping


def average_price(items):
    """Mean unit price across the cart."""
    return subtotal(items) / len(items)
