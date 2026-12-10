import pytest

from api.controllers import Subtotal
from tests.factories import order_of


@pytest.mark.parametrize(
  "lines, expected",
  [
    (((5, 1.0), (5, 1.0), (5, 1.0)), 15),
    (((2, 3.5), (1, 4.5)), 11.5),
    ((), 0),
  ],
  ids=["simple_cost", "complex_cost", "empty_order"],
)
def test_Subtotal(lines, expected):
  # Arrange
  order = order_of(*lines)
  # Act
  cost = Subtotal.calculate(order)
  # Assert
  assert cost == pytest.approx(expected)
