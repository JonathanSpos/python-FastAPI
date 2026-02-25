from abc import ABC, abstractmethod
from datetime import date

class OrderUpdaterInterface(ABC):

    @abstractmethod
    def update(self, order_id: int, new_description: str): pass