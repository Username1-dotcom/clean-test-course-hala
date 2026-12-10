"""Lightweight stand-ins for Order rows, so the pricing tests need no database or mocking library."""
from types import SimpleNamespace


def order_item(quantity, price=1.0):
  """One order line: `quantity` of a food item costing `price` each."""
  return SimpleNamespace(quantity=quantity, item=SimpleNamespace(price=price))


def order_of(*lines):
  """Build an order from (quantity, price) tuples or bare quantities."""
  items = []
  for line in lines:
    if isinstance(line, tuple):
      items.append(order_item(*line))
    else:
      items.append(order_item(line))
  return items
