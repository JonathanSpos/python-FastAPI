import pytest
from datetime import date, timedelta
from infra.db.settings.connection import DBConnectionHandler
from infra.db.repositories.orders_repository import OrdersRepository
from infra.db.entities.clients import Clients
from infra.db.entities.orders import Orders
from sqlalchemy import text

#@pytest.mark.skip(reason="Sensive Test")
def test_insert_order():
    deadline = date.today() + timedelta(days=3)

    with DBConnectionHandler() as db:
        client = Clients(name="Teste", last_name="Order", phone="999")
        db.session.add(client)
        db.session.flush()
        client_id = client.id
        db.session.commit() 

    OrdersRepository.insert_order(
        client_id=client_id,
        description="test",
        payment_type="CARTAO",
        paid=True,
        value=35.20,
        order_deadline=deadline
    )

    with DBConnectionHandler() as db:
        row = db.session.execute(text("""
            SELECT id, client_id, description, payment_type, paid, order_deadline, value
            FROM orders
            WHERE client_id = :client_id
            ORDER BY id DESC
            LIMIT 1
        """), {"client_id": client_id}).mappings().first()

        assert row is not None
        assert row["client_id"] == client_id
        assert row["description"] == "test"
        assert row["payment_type"] == "CARTAO"
        assert row["paid"] in (1, True)
        assert row["value"] == 35.20
        assert row["order_deadline"] in (deadline, deadline.isoformat())

        order_id = row["id"]

        db.session.execute(text("DELETE FROM orders WHERE id = :id"), {"id": order_id})
        db.session.execute(text("DELETE FROM clients WHERE id = :id"), {"id": client_id})
        db.session.commit()
    
@pytest.mark.skip(reason="Sensive Test")
def test_select_order():
    deadline = date.today() + timedelta(days=3)
    with DBConnectionHandler() as db:
        client = Clients(name="Teste", last_name="Order", phone="999")
        db.session.add(client)
        db.session.flush()

        mocked_client_id = client.id
        mocked_description = "test"
        mocked_payment_type = "TEST"

        new_order = Orders(
            client_id=mocked_client_id,
            description=mocked_description,
            payment_type=mocked_payment_type,
            paid=True,
            value=35.80,
            order_deadline=deadline
        )
        db.session.add(new_order)
        db.session.commit()

    response = OrdersRepository.select_order(mocked_client_id)

    assert len(response) > 0
    assert response[0].client_id == mocked_client_id
    assert response[0].description == mocked_description
    assert response[0].payment_type == mocked_payment_type
    assert response[0].paid in (True, 1)

    order_id = response[0].client_id
    print()
    print(response)

    db.session.execute(text("DELETE FROM orders WHERE id = :id"), {"id": order_id})
    db.session.execute(text("DELETE FROM clients WHERE id = :id"), {"id": mocked_client_id})
    db.session.commit()

@pytest.mark.skip(reason="Sensive Test")
def test_update_order_details():
    deadline = date.today() + timedelta(days=3)


    with DBConnectionHandler() as db:
        client = Clients(name="Teste", last_name="Order", phone="999")
        db.session.add(client)
        db.session.flush()
        client_id = client.id

        order = Orders(
            client_id=client_id,
            description="desc antiga",
            payment_type="TEST",
            paid=True,
            value=29.50,
            order_deadline=deadline
        )
        db.session.add(order)
        db.session.flush()
        order_id = order.id
        db.session.commit()

    OrdersRepository.update_order(
        order_id=order_id,
        new_description="desc nova"
    )

    with DBConnectionHandler() as db:
        row = db.session.execute(text("""
            SELECT id, description, order_deadline
            FROM orders
            WHERE id = :id
            LIMIT 1
        """), {"id": order_id}).mappings().first()

        assert row is not None
        assert row["description"] == "desc nova"
        print(row)

        db.session.execute(text("DELETE FROM orders WHERE id = :id"), {"id": order_id})
        db.session.execute(text("DELETE FROM clients WHERE id = :id"), {"id": client_id})
        db.session.commit()   

