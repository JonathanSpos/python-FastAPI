from abc import ABC, abstractmethod
from datetime import date
from typing import Dict
from domain.enums.payment_type_enum import PaymentType

class OrderCreatorInterface(ABC):

    @abstractmethod
    def create(self, client_id: int, description: str | None, value: float, payment_type: PaymentType, order_deadline: date, paid: bool=False) -> Dict: pass