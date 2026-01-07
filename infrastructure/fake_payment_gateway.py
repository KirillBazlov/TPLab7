from application.interfaces import PaymentGateway

class FakePaymentGateway(PaymentGateway):
    def charge(self, order_id, amount):
        return amount.amount_cents > 0