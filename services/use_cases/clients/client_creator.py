from typing import Dict
from domain.interfaces.clients.client_creator import ClientCreatorInterface
from domain.ports.clients_repository import ClientsRepositoryInterface
from errors.types import HttpBadRequestError
from domain.models.client import Clients

class ClientCreator(ClientCreatorInterface):
    def __init__(self, clients_repository: ClientsRepositoryInterface):
        self.__clients_repository = clients_repository

    def create(self, name: str, last_name: str, phone: str) -> Dict:
        self.__validate_name(name)
        self.__validate_last_name(last_name)
        self.__validate_phone(phone)
        created_client = self.__clients_repository.insert_client(name, last_name, phone)

        response = self.__format_response(created_client)
        return response
    
    @classmethod
    def __validate_name(cls, name: str) -> None:
        if not name.isalpha():
            raise HttpBadRequestError("Somente letras são permitidas")
        if len(name) > 18:
            raise HttpBadRequestError("Nome muito grande para a criação") 

    @classmethod
    def __validate_last_name(cls, last_name: str) -> None:
        if not last_name.isalpha():
            raise HttpBadRequestError("Valor inválido, somente letras são aceitas")
        if len(last_name) > 18:
            raise HttpBadRequestError("Sobrenome muito grande para a criação")
        
    @classmethod
    def __validate_phone(cls, phone: str) -> None:
        if not phone.isdigit():
            raise HttpBadRequestError("Valor inválido, apenas números")
        if len(phone) != 11:
            raise HttpBadRequestError("Número de telefone inválido")

    @classmethod
    def __format_response(cls, client: Clients) -> Dict:
        response = {
            "type": "Clients",
            "count": 1,
            "attributes": [{
                "id": client.id,
                "name": client.name,
                "last_name": client.last_name,
                "phone": client.phone
            }]
        }
        return response