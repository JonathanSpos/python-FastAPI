from domain.interfaces.clients.client_deleter import ClientDeleterInterface
from domain.ports.clients_repository import ClientsRepositoryInterface

class ClientDeleter(ClientDeleterInterface):
    def __init__(self, clients_repository: ClientsRepositoryInterface):
        self.__clients_repository = clients_repository

    def delete(self, id: int):
        self.__validate_id(id)
        self.__delete_client(id)

    @classmethod
    def __validate_id(cls, id: int) -> None:
        if id <= 0:
            raise Exception("Identificador inválido")
        
    def __delete_client(self, id: int):
        self.__clients_repository.delete_client(id)
