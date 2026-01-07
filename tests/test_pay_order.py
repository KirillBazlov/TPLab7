import pytest

from domain.order import Order
from domain.order_line import OrderLine
from domain.money import Money
from domain.order_status import OrderStatus
from application.pay_order_use_case import PayOrderUseCase
from infrastructure.in_memory_order_repository import InMemoryOrderRepository
from infrastructure.fake_payment_gateway import FakePaymentGateway


def test_successful_payment():
    repo = InMemoryOrderRepository()
    gateway = FakePaymentGateway()
    use_case = PayOrderUseCase(repo, gateway)

    order = Order("123")
    order.add_line(OrderLine("book", 2, Money(1999)))
    repo.save(order)

    result = use_case.execute("123")

    assert result is True
    paid_order = repo.get_by_id("123")
    assert paid_order.status == OrderStatus.PAID
    assert paid_order.total.amount_cents == 3998


def test_empty_order_payment():
    repo = InMemoryOrderRepository()
    gateway = FakePaymentGateway()
    use_case = PayOrderUseCase(repo, gateway)

    order = Order("empty")
    repo.save(order)

    with pytest.raises(ValueError, match="Cannot pay empty order"):
        use_case.execute("empty")


def test_double_payment():
    repo = InMemoryOrderRepository()
    gateway = FakePaymentGateway()
    use_case = PayOrderUseCase(repo, gateway)

    order = Order("double")
    order.add_line(OrderLine("item", 1, Money(1000)))  # 10.00 USD
    repo.save(order)

    use_case.execute("double")

    with pytest.raises(ValueError, match="Order already paid"):
        use_case.execute("double")


def test_modify_after_payment():
    order = Order("locked")
    order.add_line(OrderLine("item", 1, Money(500)))  # 5.00 USD
    order.pay()

    with pytest.raises(ValueError, match="Cannot modify paid order"):
        order.add_line(OrderLine("new", 1, Money(100)))  # 1.00 USD


def test_total_calculation():
    order = Order("calc")
    order.add_line(OrderLine("A", 3, Money(250)))
    order.add_line(OrderLine("B", 2, Money(475)))

    assert order.total.amount_cents == 1700  # 17.00 USD