from domain.interfaces.clients.client_updater import ClientUpdaterInterface
from domain.ports.clients_repository import ClientsRepositoryInterface
from errors.types import HttpBadRequestError, HttpNotFoundError
from domain.models.client import Clients

from typing import Dict, List


class ClientUpdater(ClientUpdaterInterface):
    def __init__(self, clients_repository: ClientsRepositoryInterface):
        self.__clients_repository = clients_repository

    def update(self, id: int, phone: str):
        self.__validate_id(id)
        self.__validate_phone(phone)
        self.__validate_client(id, phone)
        updated_client = self.__clients_repository.update_client(id, phone)
        
        response = self.__format_response(updated_client)
        return response

    @classmethod
    def __validate_id(cls, id: int) -> None:
        if id <= 0:
            raise HttpBadRequestError("Identificador deve ser positivo")
        
    @classmethod
    def __validate_phone(cls, phone: str) -> None:
        if not phone.isdigit():
            raise HttpBadRequestError("Valor inválido, somente números são permitidos")
        if len(phone) != 11:
            raise HttpBadRequestError("Número de telefone inválido")
        
    def __validate_client(self, id: int, new_phone: str) -> bool:
        if self.__clients_repository.update_client(id, new_phone) is None:
            raise HttpNotFoundError("Cliente não encontrado")
        

    @classmethod
    def __format_response(cls, client: Clients) -> Dict:
        return {
            "type": "Clients",
            "count": 1,
            "attributes": [{
                "id": client.id,
                "name": client.name,
                "last_name": client.last_name,
                "phone": client.phone
            }]
        }