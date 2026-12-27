FREE_SHIPPING_MINIMUM_CENTS = 10000
STANDARD_SHIPPING_CENTS = 1200


def shipping_cost_cents(subtotal_cents: int) -> int:
    """Shipping is free at or above the published minimum."""
    if subtotal_cents >= FREE_SHIPPING_MINIMUM_CENTS:
        return 0
    return STANDARD_SHIPPING_CENTS
