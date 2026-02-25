from typing import List
from datetime import date, timedelta
from domain.models.orders import Orders
from domain.enums.payment_type_enum import PaymentType


class OrdersRepositorySpy():
    def __init__(self):
        self.insert_order_attributes = {}
        self.select_order_attributes = {}
        self.delete_order_attributes = {}
        self.update_order_attributes = {}

    def insert_order(self, client_id: int, description: str | None, value: float, payment_type: PaymentType, order_deadline: date, paid: bool = False):
        self.insert_order_attributes["client_id"] = client_id
        self.insert_order_attributes["description"] = description
        self.insert_order_attributes["value"] = value
        self.insert_order_attributes["payment_type"] = payment_type
        self.insert_order_attributes["order_deadline"] = order_deadline
        self.insert_order_attributes["paid"] = paid

    def select_order(self, client_id: int) -> List[Orders]:
        self.select_order_attributes["client_id"] = client_id
        deadline = date.today() + timedelta(days=5)
        return [
            Orders(23, 22, 'test', 40.50, 'boleto', deadline, True),
            Orders(25, 21, 'ola', 35.10, 'CARTAO', deadline, False)
        ]
    
    def update_order(self, order_id: int, new_description: str):
        self.update_order_attributes = {
            "order_id": order_id,
            "new_description": new_description,
        }

    def delete_order(self, id: int):
        self.delete_order_attributes = {"id": id}