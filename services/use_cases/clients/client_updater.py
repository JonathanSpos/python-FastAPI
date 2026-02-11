from domain.interfaces.clients.client_updater import ClientUpdaterInterface
from domain.ports.clients_repository import ClientsRepositoryInterface

class ClientUpdater(ClientUpdaterInterface):
    def __init__(self, clients_repository: ClientsRepositoryInterface):
        self.__clients_repository = clients_repository

    def update(self, id: int, phone: str):
        self.__validate_id(id)
        self.__validate_phone(phone)
        self.__update_client(id, phone)

    @classmethod
    def __validate_id(cls, id: int) -> None:
        if id <= 0:
            raise ValueError("Identificador inválido")
        
    @classmethod
    def __validate_phone(cls, phone: str) -> None:
        if not phone.isdigit():
            raise TypeError("Valor inválido, somente números são permitidos")
        if len(phone) != 11:
            raise Exception("Número de telefone inválido")
    
    def __update_client(self, id: int, phone: str):
        self.__clients_repository.update_client(id, phone)