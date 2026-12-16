"""Cart pricing rules used by the demo service."""

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP


TAX_RATE = Decimal("0.08")


@dataclass(frozen=True)
class LineItem:
    sku: str
    unit_price: Decimal
    quantity: int = 1

    def subtotal(self) -> Decimal:
        if self.quantity < 1:
            raise ValueError("quantity must be positive")
        if self.unit_price < 0:
            raise ValueError("unit price cannot be negative")
        return self.unit_price * self.quantity


def calculate_total(items: list[LineItem], discount: Decimal = Decimal("0")) -> Decimal:
    """Return the tax-inclusive total, rounded to cents."""
    if discount < 0 or discount > 1:
        raise ValueError("discount must be between 0 and 1")

    subtotal = sum((item.subtotal() for item in items), Decimal("0"))
    discounted = subtotal * (Decimal("1") - discount)
    total = discounted * (Decimal("1") + TAX_RATE)
    return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
