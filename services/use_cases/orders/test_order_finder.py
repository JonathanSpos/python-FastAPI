from infra.db.tests.orders_repository import OrdersRepositorySpy
from .order_finder import OrderFinder
import pytest

@pytest.mark.skip(reason="Sensive Test")
def test_find():
    client_id = 1

    repo = OrdersRepositorySpy()
    order_finder = OrderFinder(repo)

    response = order_finder.find(client_id)

    assert repo.select_order_attributes["client_id"] == client_id

    assert response["type"] == "Orders"
    assert response["count"] == len(response["attributes"])
    assert response["attributes"] != ['']

    print(response)
