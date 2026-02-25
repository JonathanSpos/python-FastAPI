from infra.db.settings.connection import DBConnectionHandler
from infra.db.entities.clients import Clients as ClientsEntity
from domain.models.client import Clients
from domain.ports.clients_repository import ClientsRepositoryInterface
from typing import List


class ClientsRepository(ClientsRepositoryInterface):

    @classmethod
    def insert_client(cls, name: str, last_name: str, phone: str): # CREATE
        with DBConnectionHandler() as database:
            try:
                new_registry = ClientsEntity(
                    name=name,
                    last_name=last_name,
                    phone=phone
                )
                database.session.add(new_registry)
                database.session.commit()
                database.session.refresh(new_registry)

                return new_registry

            except Exception as exception:
                database.session.rollback()
                raise exception    

    @classmethod
    def select_client(cls, name: str) -> List[Clients]: # READ
        with DBConnectionHandler() as database:
            try:
                clients = (database.session
                .query(ClientsEntity)
                .filter(ClientsEntity.name == name)
                .order_by(ClientsEntity.id.desc())
                .all())
                return clients
            except Exception as exception:
                database.session.rollback()
                raise exception
    
    @classmethod
    def delete_client(cls, id: int): # DELETE
        with DBConnectionHandler() as database:
            try:
                delete_client = database.session.get(ClientsEntity, id)
                if delete_client is None:
                    return None
                
                database.session.delete(delete_client)
                database.session.commit()
            except Exception as exception:
                database.session.rollback()
                raise exception
    
    @classmethod
    def update_client(cls, id: int, new_phone: str) -> None: # UPDATE
        with DBConnectionHandler() as database:
            try:
                client = database.session.get(ClientsEntity, id)
                if client is None:
                    return None
                
                client.phone = new_phone
                database.session.commit()
                database.session.refresh(client)

                return client
            except Exception as exception:
                database.session.rollback()
                raise exception
            
    @classmethod
    def find_by_id(cls, id: int) -> bool:
        with DBConnectionHandler() as database:
            try:
                client = database.session.get(ClientsEntity, id)
                if client is None:
                    return None
                return client
            except Exception as exception:
                raise exception