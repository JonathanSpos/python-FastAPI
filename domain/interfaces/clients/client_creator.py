from abc import ABC, abstractmethod

class ClientCreatorInterface(ABC):

    @abstractmethod
    def create(self, name: str, last_name: str, phone: str): pass