import pytest

from api.controllers import Tax, DEFAULT_DELIVERY_FEE


@pytest.mark.parametrize(
  "subtotal, delivery_fee, expected",
  [
    (15, DEFAULT_DELIVERY_FEE, 1.53),   # (15 + 3.50) * 8.25% = 1.526 -> 1.53
    (20, 5.00, 2.06),                   # (20 + 5.00) * 8.25% = 2.0625 -> 2.06
    (0, 0, 0),                          # nothing ordered, no tax
  ],
  ids=["simple_tax_default_fee", "medium_fee", "zero"],
)
def test_Tax(subtotal, delivery_fee, expected):
  # Act
  tax = Tax.calculate(subtotal, delivery_fee)
  # Assert
  assert tax == pytest.approx(expected)
