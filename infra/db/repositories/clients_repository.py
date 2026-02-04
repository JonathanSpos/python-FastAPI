from infra.db.settings.connection import DBConnectionHandler
from infra.db.entities.client import Clients as ClientsEntity

class ClientsRepository:

    @classmethod
    def insert_client(cls, name: str, last_name: str, phone: str):
        with DBConnectionHandler() as database:
            try:
                new_registry = ClientsEntity(
                    name=name,
                    last_name=last_name,
                    phone=phone
                )
                database.session.add(new_registry)
                database.session.commit()

            except Exception as exception:
                database.session.rollback()
                raise exception    
            