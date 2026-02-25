from domain.interfaces.clients.client_deleter import ClientDeleterInterface
from domain.ports.clients_repository import ClientsRepositoryInterface
from errors.types import HttpBadRequestError, HttpNotFoundError

class ClientDeleter(ClientDeleterInterface):
    def __init__(self, clients_repository: ClientsRepositoryInterface):
        self.__clients_repository = clients_repository

    def delete(self, id: int):
        self.__validate_id(id)
        self.__validate_client(id)
        self.__delete_client(id)

    @classmethod
    def __validate_id(cls, id: int) -> None:
        if id <= 0:
            raise HttpBadRequestError("Identificador deve ser positivo")
    
    def __validate_client(self, id: int) -> None:
        if self.__clients_repository.find_by_id(id) is None:
            raise HttpNotFoundError("Cliente não encontrado")
        
    def __delete_client(self, id: int):
        self.__clients_repository.delete_client(id)
