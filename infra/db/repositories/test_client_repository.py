import pytest
from sqlalchemy import text
from infra.db.settings.connection import DBConnectionHandler
from infra.db.repositories.clients_repository import ClientsRepository  

@pytest.mark.skip(reason="Sensive Test")
def test_insert_client():
    mocked_first_name = "first"
    mocked_last_name = "last"
    mocked_phone = "20"

    repo = ClientsRepository()
    repo.insert_client(mocked_first_name, mocked_last_name, mocked_phone)

    with DBConnectionHandler() as db:
        row = db.session.execute(text("""
            SELECT id, name, last_name, phone
            FROM clients
            WHERE name = :name
              AND last_name = :last_name
              AND phone = :phone
            ORDER BY id DESC
            LIMIT 1
        """), {
            "name": mocked_first_name,
            "last_name": mocked_last_name,
            "phone": mocked_phone
        }).mappings().first()

        assert row is not None
        assert row["name"] == mocked_first_name
        assert row["last_name"] == mocked_last_name
        assert row["phone"] == mocked_phone

        db.session.execute(text("DELETE FROM clients WHERE id = :id"), {"id": row["id"]})
        db.session.commit()

@pytest.mark.skip(reason="Sensive Test")
def test_select_client():
    mocked_first_name = "first"
    mocked_last_name = "last"
    mocked_phone = "20"

    repo = ClientsRepository()
    repo.insert_client(mocked_first_name, mocked_last_name, mocked_phone)

    response = repo.select_client(mocked_first_name)

    if isinstance(response, str):
        assert response == mocked_first_name
    elif isinstance(response, list):
        assert len(response) > 0
        assert getattr(response[0], "name", None) == mocked_first_name
    else:
        assert getattr(response, "name", None) == mocked_first_name

    
    with DBConnectionHandler() as db:
        row = db.session.execute(text("""
            SELECT id, name, last_name, phone
            FROM clients
            WHERE name = :name
            ORDER BY id DESC
            LIMIT 1
        """), {"name": mocked_first_name}).mappings().first()

        print(response)

        assert row is not None
        assert row["name"] == mocked_first_name
        assert row["last_name"] == mocked_last_name
        assert row["phone"] == mocked_phone

        db.session.execute(text("DELETE FROM clients WHERE id = :id"), {"id": row["id"]})
        db.session.commit()

@pytest.mark.skip(reason="Sensive Test")    
def test_delete_client():
    mocked_first_name = "first"
    mocked_last_name = "last"
    mocked_phone = "20"

    repo = ClientsRepository()
    repo.insert_client(mocked_first_name, mocked_last_name, mocked_phone)

    with DBConnectionHandler() as db:
        row = db.session.execute(text("""
            SELECT id
            FROM clients
            WHERE name = :name
              AND last_name = :last_name
              AND phone = :phone
            ORDER BY id DESC
            LIMIT 1
        """), {
            "name": mocked_first_name,
            "last_name": mocked_last_name,
            "phone": mocked_phone
        }).mappings().first()

        assert row is not None
        client_id = row["id"]

    repo.delete_client(client_id)  

    with DBConnectionHandler() as db:
        deleted = db.session.execute(text("""
            SELECT id FROM clients WHERE id = :id
        """), {"id": client_id}).mappings().first()

        assert deleted is None

@pytest.mark.skip(reason="Sensive Test")    
def test_update_client():
    mocked_name = "first"
    mocked_last_name = "last"
    mocked_phone = "0000"
    new_mocked_phone = "9999"

    with DBConnectionHandler() as db:
        db.session.execute(
            text("""
                INSERT INTO clients (name, last_name, phone)
                VALUES (:name, :last_name, :phone)
            """),
            {"name": mocked_name, "last_name": mocked_last_name, "phone": mocked_phone}
        )
        db.session.commit()

        client_id = db.session.execute(text("""
            SELECT id
            FROM clients
            WHERE name = :name AND last_name = :last_name AND phone = :phone
            ORDER BY id DESC
            LIMIT 1
        """), {
            "name": mocked_name,
            "last_name": mocked_last_name,
            "phone": mocked_phone
        }).scalar_one()

    repo = ClientsRepository()
    repo.update_client(client_id, new_mocked_phone)

    with DBConnectionHandler() as db:
        row = db.session.execute(text("""
            SELECT id, name, last_name, phone
            FROM clients
            WHERE id = :id
            LIMIT 1
        """), {"id": client_id}).mappings().first()

        assert row is not None
        assert row["name"] == mocked_name
        assert row["last_name"] == mocked_last_name
        assert row["phone"] == new_mocked_phone
        print(row)

        db.session.execute(text("DELETE FROM clients WHERE id = :id"), {"id": client_id})
        db.session.commit()
 