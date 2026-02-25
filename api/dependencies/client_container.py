from infra.db.repositories.clients_repository import ClientsRepository

from services.use_cases.clients.client_creator import ClientCreator
from services.use_cases.clients.client_finder import ClientFinder
from services.use_cases.clients.client_deleter import ClientDeleter
from services.use_cases.clients.client_updater import ClientUpdater

class ClientsContainer:
    def __init__(self) -> None:
        self._repo = ClientsRepository()  
    
    def repo(self) -> ClientsRepository:
        return self._repo
    
    def creator(self) -> ClientCreator:
        return ClientCreator(self.repo())  
    
    def updater(self) -> ClientUpdater:
        return ClientUpdater(self.repo())
    
    def deleter(self) -> ClientDeleter:
        return ClientDeleter(self.repo())
    
    def finder(self) -> ClientFinder:
        return ClientFinder(self.repo())


clients_container = ClientsContainer()

def get_client_creator() -> ClientCreator:
    return clients_container.creator()

def get_client_updater() -> ClientUpdater:
    return clients_container.updater()

def get_client_deleter() -> ClientDeleter:
    return clients_container.deleter()

def get_client_finder() -> ClientFinder:
    return clients_container.finder()
