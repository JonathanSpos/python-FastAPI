import pytest
from sqlalchemy import text
from infra.db.settings.connection import DBConnectionHandler
from infra.db.repositories.clients_repository import ClientsRepository  # ajuste o import

@pytest.fixture
def conn():
    db = DBConnectionHandler()
    with db.get_engine().connect() as connection:
        # Opcional: garante FK no SQLite
        connection.execute(text("PRAGMA foreign_keys=ON"))
        yield connection
        connection.rollback()  # garante limpeza se algo ficar pendente

@pytest.mark.skip(reason="Sensive test")
def test_insert_client(conn):
    mocked_first_name = "first"
    mocked_last_name = "last"
    mocked_phone = "20"

    repo = ClientsRepository()
    repo.insert_client(mocked_first_name, mocked_last_name, mocked_phone)

    sql = text("""
        SELECT id, name, last_name, phone
        FROM clients
        WHERE name = :name
          AND last_name = :last_name
          AND phone = :phone
        ORDER BY id DESC
        LIMIT 1
    """)

    row = conn.execute(sql, {
        "name": mocked_first_name,
        "last_name": mocked_last_name,
        "phone": mocked_phone
    }).mappings().first()

    assert row is not None
    assert row["name"] == mocked_first_name
    assert row["last_name"] == mocked_last_name
    assert row["phone"] == mocked_phone

    # cleanup
    conn.execute(text("DELETE FROM clients WHERE id = :id"), {"id": row["id"]})
    conn.commit()
