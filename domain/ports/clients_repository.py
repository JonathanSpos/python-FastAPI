from abc import ABC, abstractmethod
from domain.models.client import Clients
from typing import List

class ClientsRepositoryInterface(ABC):

    @abstractmethod
    def insert_client(self, name: str, last_name: str, phone: str): pass # CREATE
    
    @abstractmethod
    def select_client(self, name: str) -> List[Clients]: pass # READ
    
    @abstractmethod
    def delete_client(self, id: int): pass # DELETE
    
    @abstractmethod
    def update_client(self, id: int, new_phone: str) -> None: pass # UPDATE

    @abstractmethod
    def find_by_id(self, id: int) -> bool: pass