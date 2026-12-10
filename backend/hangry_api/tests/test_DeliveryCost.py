import pytest

from api.controllers import Delivery, DEFAULT_DELIVERY_FEE
from tests.factories import order_of


def test_DefaultFeeIs350():
  assert DEFAULT_DELIVERY_FEE == 3.50


@pytest.mark.parametrize(
  "quantities, distance, expected",
  [
    # Large tier: more than 10 items AND more than 5 miles
    ((5, 5, 5), 6, 7.50),
    ((11,), 6, 7.50),
    # Medium tier: more than 5 items AND more than 3 miles
    ((2, 2, 2), 4, 5.00),
    ((5, 5), 6, 5.00),        # exactly 10 items is not "lots"
    ((5, 5, 5), 5, 5.00),     # exactly 5 miles is not "far"
    # Default fee: everything else
    ((3, 1), 2, 3.50),
    ((5,), 4, 3.50),          # exactly 5 items is not "medium"
    ((2, 2, 2), 3, 3.50),     # exactly 3 miles is not "medium"
    ((5, 5, 5), 2, 3.50),     # lots of items, but close by
    ((), 10, 3.50),           # empty order
  ],
  ids=[
    "lots_of_items_far",
    "eleven_items_far",
    "middle_of_the_road",
    "ten_items_far",
    "lots_of_items_five_miles",
    "little_items",
    "five_items",
    "three_miles",
    "lots_of_items_close",
    "empty_order",
  ],
)
def test_DeliveryFee(quantities, distance, expected):
  # Arrange
  order = order_of(*quantities)
  # Act
  cost = Delivery.calculate(order, distance)
  # Assert
  assert cost == pytest.approx(expected)
