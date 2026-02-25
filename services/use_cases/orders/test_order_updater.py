import pytest
from services.use_cases.orders.order_updater import OrderUpdater  
from infra.db.tests.orders_repository import OrdersRepositorySpy  

@pytest.mark.skip(reason="Sensive Test")
def test_order_updater_success_calls():
    repo = OrdersRepositorySpy()
    use_case = OrderUpdater(repo)

    order_id = 10
    new_description = "Nova descrição"


    use_case.update(order_id, new_description)

    assert repo.update_order_attributes["order_id"] == order_id
    assert repo.update_order_attributes["new_description"] == new_description

@pytest.mark.skip(reason="Sensive Test")
def test_order_updater_invalid_id_raises():
    repo = OrdersRepositorySpy()
    use_case = OrderUpdater(repo)

    with pytest.raises(ValueError):
        use_case.update(0, "Nova descrição")

    assert repo.update_order_attributes == {}

@pytest.mark.skip(reason="Sensive Test")
def test_order_updater_invalid_description_raises():
    repo = OrdersRepositorySpy()
    use_case = OrderUpdater(repo)

    with pytest.raises(Exception):
        use_case.update(1, "  a ")

    assert repo.update_order_attributes == {}

