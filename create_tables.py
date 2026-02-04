from infra.db.settings.connection import DBConnectionHandler
from infra.db.settings.base import Base

# importa os models para registrar no metadata
from infra.db.entities.client import Clients
from infra.db.entities.order import Orders  

def create_tables():
    with DBConnectionHandler() as db:
        Base.metadata.create_all(db.get_engine())
    print("Tabelas criadas com sucesso")

if __name__ == "__main__":
    create_tables()