from .order_status import OrderStatus
from .money import Money


class Order:
    def __init__(self, order_id):
        self.order_id = order_id
        self.lines = []
        self.status = OrderStatus.CREATED

    @property
    def total(self):
        if not self.lines:
            return Money(0)

        currency = self.lines[0].price.currency
        total_cents = sum(line.total().amount_cents for line in self.lines)
        return Money(total_cents, currency)

    def pay(self):
        if self.status == OrderStatus.PAID:
            raise ValueError("Order already paid")
        if not self.lines:
            raise ValueError("Cannot pay empty order")
        self.status = OrderStatus.PAID

    def add_line(self, line):
        if self.status == OrderStatus.PAID:
            raise ValueError("Cannot modify paid order")
        self.lines.append(line)