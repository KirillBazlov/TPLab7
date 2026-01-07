from .money import Money

class OrderLine:
    def __init__(self, product_id, quantity, price):
        self.product_id = product_id
        self.quantity = quantity
        self.price = price

    def total(self):
        total_cents = self.price.amount_cents * self.quantity
        return Money(total_cents, self.price.currency)