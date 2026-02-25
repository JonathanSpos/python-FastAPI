from abc import ABC, abstractmethod
from typing import List
from datetime import date
from domain.enums.payment_type_enum import PaymentType
from domain.models.orders import Orders

class OrdersRepositoryInterface(ABC):

    @abstractmethod
    def insert_order(self, client_id: int, description: str | None, value: float, payment_type: PaymentType, order_deadline: date, paid=False): pass

    @abstractmethod
    def select_order(self, client_id: int) -> List[Orders]: pass
    
    @abstractmethod
    def delete_order(self, id: int): pass

    @abstractmethod
    def update_order(self, order_id: int, new_description: str): pass

    @abstractmethod
    def find_by_order_id(self, order_id: int) -> bool: pass
    