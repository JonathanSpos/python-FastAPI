from abc import ABC, abstractmethod

class OrderDeleterInterface(ABC):

    @abstractmethod
    def delete(self, id: int): pass