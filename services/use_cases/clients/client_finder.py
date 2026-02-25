from domain.interfaces.clients.client_finder import ClientFinderInterface
from domain.ports.clients_repository import ClientsRepositoryInterface
from domain.models.client import Clients
from errors.types import HttpBadRequestError, HttpNotFoundError
from typing import Dict, List

class ClientFinder(ClientFinderInterface):
    def __init__(self, clients_repository: ClientsRepositoryInterface) -> None:
        self.__clients_repository = clients_repository
        
    def find(self, name: str) -> Dict:
        self.__validate_name(name)

        clients = self.__search_client(name)
        response = self.__format_response(clients)
        return response
    
    @classmethod
    def __validate_name(cls, name: str) -> None:
        if not name.isalpha(): # levanta um erro caso a busca não seja com apenas letras
            raise HttpBadRequestError('Nome inválido para a busca')
        
        if len(name) > 18: # levanta erro caso o nome seja muito grande
            raise HttpBadRequestError('Nome muito grande para a busca')
        
    def __search_client(self, name: str) -> List[Clients]:
        clients = self.__clients_repository.select_client(name)
        if clients == []: # levanta erro caso o cliente não for encontrado
            raise HttpNotFoundError('Cliente não encontrado')
        return clients          

    @classmethod     
    def __format_response(cls, clients: List[Clients]) -> Dict:
        attributes = []
        for client in clients:
            attributes.append({"id": client.id, "name": client.name, "last_name": client.last_name, "phone": client.phone})

        response = {
            "type": "Clients",
            "count": len(clients),
            "attributes": attributes
        }

        return response