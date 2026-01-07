class Money:
    def __init__(self, amount_cents, currency="USD"):
        self.amount_cents = int(amount_cents)
        self.currency = currency

        if self.amount_cents < 0:
            raise ValueError("Money amount cannot be negative")

    @property
    def amount(self):
        return self.amount_cents / 100

    @classmethod
    def from_dollars(cls, dollars, currency="USD"):
        return cls(int(round(dollars * 100)), currency)