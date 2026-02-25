from pydantic import BaseModel, Field, condecimal
from datetime import date
from domain.enums.payment_type_enum import PaymentType


class OrderCreateRequest(BaseModel):
    description: str = Field(min_length=0, max_length=255)
    order_value: condecimal(max_digits=10, decimal_places=2) 
    order_payment_type: PaymentType
    order_deadline: date
    order_status: bool = False

class OrderUpdateRequest(BaseModel):
    new_description: str = Field(min_length=0, max_length=255)

class OrderAttributes(BaseModel):
    id: int
    client_id: int
    description: str
    order_status: bool
    order_value: condecimal(max_digits=10, decimal_places=2)
    order_payment_type: PaymentType
    order_deadline: date
    order_date: date

class OrdersEnvelope(BaseModel):
    type: str = "Orders"
    count: int
    attributes: list[OrderAttributes]