import pytest
from datetime import date, timedelta

from services.use_cases.orders.order_creator import OrderCreator  
from infra.db.tests.orders_repository import OrdersRepositorySpy  

@pytest.mark.skip(reason="Sensive Test")
def test_order_creator_success_calls_insert_order():
    repo = OrdersRepositorySpy()
    use_case = OrderCreator(repo)

    client_id = 1
    description = "Cores: rosa"
    value = 35.20
    payment_type = "PIX"
    deadline = date.today() + timedelta(days=3)
    paid = True

    use_case.create(client_id, description, value, payment_type, deadline, paid)

    assert repo.insert_order_attributes["client_id"] == client_id
    assert repo.insert_order_attributes["description"] == description
    assert repo.insert_order_attributes["value"] == value
    assert repo.insert_order_attributes["payment_type"] == payment_type
    assert repo.insert_order_attributes["order_deadline"] == deadline
    assert repo.insert_order_attributes["paid"] == paid

@pytest.mark.skip(reason="Sensive Test")
def test_order_creator_invalid_client_id_raises():
    repo = OrdersRepositorySpy()
    use_case = OrderCreator(repo)

    try:
        use_case.create(0, "Cores: rosa", 5.90, "PIX", date.today() + timedelta(days=3), False)
        assert False
    except Exception as exception:
        assert str(exception) == 'Erro, valor abaixo ou igual a zero não são permitidos'

@pytest.mark.skip(reason="Sensive Test")        
def test_order_creator_invalid_description_raises():
    repo = OrdersRepositorySpy()
    use_case = OrderCreator(repo)

    with pytest.raises(Exception):
        use_case.create(1, "  a ", 14.70, "PIX", date.today() + timedelta(days=3), False)

    assert repo.insert_order_attributes == {}

@pytest.mark.skip(reason="Sensive Test")
def test_order_creator_invalid_payment_type_value_raises():
    repo = OrdersRepositorySpy()
    use_case = OrderCreator(repo)

    with pytest.raises(ValueError):
        use_case.create(1, "Cores: rosa", 29.70, "BOLETO", date.today() + timedelta(days=3), False)

    assert repo.insert_order_attributes == {}

@pytest.mark.skip(reason="Sensive Test")
def test_order_creator_deadline_in_past_raises():
    repo = OrdersRepositorySpy()
    use_case = OrderCreator(repo)

    with pytest.raises(Exception):
        use_case.create(1, "Cores: rosa", "PIX", date.today() - timedelta(days=1), False)

    assert repo.insert_order_attributes == {}