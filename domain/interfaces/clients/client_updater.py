from abc import ABC, abstractmethod

class ClientUpdaterInterface(ABC):

    @abstractmethod
    def update(self, id: int, phone: str): pass