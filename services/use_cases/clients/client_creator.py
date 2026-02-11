from domain.interfaces.clients.client_creator import ClientCreatorInterface
from domain.ports.clients_repository import ClientsRepositoryInterface

class ClientCreator(ClientCreatorInterface):
    def __init__(self, clients_repository: ClientsRepositoryInterface):
        self.__clients_repository = clients_repository

    def create(self, name: str, last_name: str, phone: str):
        self.__validate_name(name)
        self.__validate_last_name(last_name)
        self.__validate_phone(phone)
        self.__create_client(name, last_name, phone)
    
    @classmethod
    def __validate_name(cls, name: str) -> None:
        if not name.isalpha():
            raise TypeError("Somente letras são permitidas")
        if len(name) > 18:
            raise Exception("Nome muito grande para a criação") 

    @classmethod
    def __validate_last_name(cls, last_name: str) -> None:
        if not last_name.isalpha():
            raise TypeError("Valor inválido, somente letras são aceitas")
        if len(last_name) > 18:
            raise Exception("Sobrenome muito grande para a criação")
        
    @classmethod
    def __validate_phone(cls, phone: str) -> None:
        if not phone.isdigit():
            raise TypeError("Valor inválido, apenas números")
        if len(phone) != 11:
            raise Exception("Número de telefone inválido")
        
    def __create_client(self, name: str, last_name: str, phone: str):
        self.__clients_repository.insert_client(name, last_name, phone)
        