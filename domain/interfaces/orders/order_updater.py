from abc import ABC, abstractmethod
from datetime import date

class OrderUpdaterInterface(ABC):

    @abstractmethod
    def update(self, new_description: str, order_deadline: date = None): pass