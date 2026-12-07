"""Shopping cart totals."""


def subtotal(items):
    """Sum of price * quantity over every item."""
    total = 0
    for item in items:
        total += item["price"] * item["quantity"]
    return total


def apply_discount(amount, rate):
    """Reduce amount by rate, a fraction between 0 and 1."""
    return amount - amount * rate


def total_with_tax(items, tax_rate):
    """Subtotal plus tax, rounded to cents."""
    amount = subtotal(items)
    return round(amount + amount * tax_rate, 2)


def apply_coupon(amount, coupon):
    """Apply a coupon dict {"percent": int}."""
    return apply_discount(amount, coupon["percent"])
