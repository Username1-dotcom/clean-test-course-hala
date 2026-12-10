import pytest

from api.controllers import Delivery, Total, DEFAULT_DELIVERY_FEE
from tests.factories import order_of


def test_TotalWithDefaultFee():
  # Arrange: subtotal 15.00, default delivery fee 3.50
  order = order_of((5, 1.0), (5, 1.0), (5, 1.0))
  # Act
  total = Total.calculate(order, DEFAULT_DELIVERY_FEE)
  # Assert: (15 + 3.50) * 1.0825 = 20.026 -> 20.03
  assert total == pytest.approx(20.03)


def test_TotalUsesDeliveryFee():
  # Arrange: 4 items, 2 miles -> default fee; subtotal 4 * 2.50 = 10.00
  order = order_of((3, 2.5), (1, 2.5))
  fee = Delivery.calculate(order, 2)
  # Act
  total = Total.calculate(order, fee)
  # Assert: (10 + 3.50) * 1.0825 = 14.61375 -> 14.61
  assert fee == pytest.approx(3.50)
  assert total == pytest.approx(14.61)


def test_TotalEmptyOrderNoFee():
  assert Total.calculate(order_of(), 0) == 0
