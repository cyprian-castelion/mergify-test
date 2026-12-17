from decimal import Decimal

import pytest

from merge_queue_demo.cart import LineItem, calculate_total


def test_calculates_tax_inclusive_total() -> None:
    items = [
        LineItem("coffee", Decimal("12.50"), quantity=2),
        LineItem("mug", Decimal("7.25")),
    ]

    assert calculate_total(items) == Decimal("34.83")


def test_applies_discount_before_tax() -> None:
    assert calculate_total([LineItem("book", Decimal("25"))], Decimal("0.20")) == Decimal("21.60")


@pytest.mark.parametrize(
    "item",
    [LineItem("bad-quantity", Decimal("1"), quantity=0), LineItem("bad-price", Decimal("-1"))],
)
def test_rejects_invalid_items(item: LineItem) -> None:
    with pytest.raises(ValueError):
        calculate_total([item])


def test_rejects_invalid_discount() -> None:
    with pytest.raises(ValueError):
        calculate_total([], Decimal("1.01"))


def test_queue_failure_scenario() -> None:
    assert calculate_total([LineItem("queue-failure", Decimal("10"))]) == Decimal("10.00")


def test_full_discount_removes_subtotal_before_tax() -> None:
    assert calculate_total([LineItem("freebie", Decimal("10"))], Decimal("1")) == Decimal("0.00")
