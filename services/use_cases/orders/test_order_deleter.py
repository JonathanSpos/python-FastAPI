import pytest
from services.use_cases.orders.order_deleter import OrderDeleter
from infra.db.tests.orders_repository import OrdersRepositorySpy

@pytest.mark.skip(reason="Sensive Test")
def test_order_deleter_success_calls_delete_order():
    repo = OrdersRepositorySpy()
    use_case = OrderDeleter(repo)

    use_case.delete(5)

    assert repo.delete_order_attributes["id"] == 5

@pytest.mark.skip(reason="Sensive Test")
def test_order_deleter_invalid_id_raises():
    repo = OrdersRepositorySpy()
    use_case = OrderDeleter(repo)

    with pytest.raises(ValueError):
        use_case.delete(0)

    assert repo.delete_order_attributes == {}