from datetime import date
from domain.enums.payment_type_enum import PaymentType

class Orders:
    def __init__(self, id: int, client_id: int, description: str, payment_type: PaymentType, order_deadline: date, paid: bool = False):
        self.id = id
        self.client_id = client_id
        self.description = description
        self.payment_type = payment_type
        self.order_deadline = order_deadline
        self.paid = paid