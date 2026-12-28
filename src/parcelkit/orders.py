"""Reads order files: comma-separated text with a header line."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    number: str
    customer: str
    grams: int


def read_orders(text: str) -> list[Order]:
    """Read orders from CSV text with the columns number, customer and grams."""
    import csv
    lines = [line for line in text.splitlines() if line.strip()]
    orders = []
    reader = csv.reader(lines)
    try:
        next(reader)
    except StopIteration:
        return []
    for number, customer, grams in reader:
        orders.append(Order(number.strip(), customer.strip(), int(grams)))
    return orders


def total_grams(orders: list[Order]) -> int:
    return sum(order.grams for order in orders)
