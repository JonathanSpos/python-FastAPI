from abc import ABC, abstractmethod

class ClientDeleterInterface(ABC):

    @abstractmethod
    def delete(self, id: int): pass