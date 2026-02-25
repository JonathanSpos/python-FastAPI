from domain.interfaces.orders.order_creator import OrderCreatorInterface
from domain.ports.orders_repository import OrdersRepositoryInterface
from domain.enums.payment_type_enum import PaymentType
from errors.types import HttpBadRequestError, HttpNotFoundError
from domain.ports.clients_repository import ClientsRepositoryInterface
from domain.models.orders import Orders
from datetime import date
from typing import Dict

class OrderCreator(OrderCreatorInterface):
    def __init__(self, orders_repository: OrdersRepositoryInterface, clients_repository: ClientsRepositoryInterface):
        self.__orders_repository = orders_repository
        self.__clients_repository = clients_repository

    def create(self, client_id: int, description: str | None, value: float, payment_type: PaymentType, order_deadline: date, paid: bool=False) -> Dict:  
        self.__validate_client_id(client_id)
        self.__validate_description(description)
        self.__validate_value(value)
        self.__validate_payment_type(payment_type)
        self.__validate_order_deadline(order_deadline)
        self.__validate_paid(paid)
        self.__validate_client(client_id)
        created_order = self.__orders_repository.insert_order(client_id, description, value, payment_type, order_deadline, paid)    

        response = self.__format_response(created_order)
        return response


    @classmethod
    def __validate_client_id(cls, client_id: int):
        if client_id <= 0:
            raise HttpBadRequestError("Erro, valor abaixo ou igual a zero não são permitidos")
        
    def __validate_client(self, client_id: int) -> bool:
        if self.__clients_repository.find_by_id(client_id) is None:
            raise HttpNotFoundError("Cliente não encontrado")
        return True
        
    @classmethod
    def __validate_description(cls, description: str) -> None:
        if len(description.strip()) < 0:
            raise HttpBadRequestError("Descrição inválida")
        
    @classmethod
    def __validate_value(cls, value: float) -> None:
        if value < 0:
            raise HttpBadRequestError("Valor inválido")

    def __validate_payment_type(self, payment_type: PaymentType) -> PaymentType:
        if not isinstance(payment_type, PaymentType):
            raise HttpBadRequestError("Forma de pagamento inválida.")
        return payment_type
        
    @classmethod
    def __validate_order_deadline(cls, order_deadline: date) -> None:
        if order_deadline < date.today():
            raise HttpBadRequestError("Erro, o prazo não pode ser no passado")
        
    @classmethod
    def __validate_paid(cls, paid: bool = False) -> None:
        if not isinstance(paid, bool):
            raise HttpBadRequestError("Erro, valor inválido para um boolean")
        
    @classmethod
    def __format_response(cls, order: Orders) -> Dict:    
        response = {
            "type": "Orders",
            "count": 1,
            "attributes": [{
            "id": order.id,
            "client_id": order.client_id,
            "description": order.description,
            "order_value": order.value,
            "order_payment_type": order.payment_type,
            "order_date": order.order_date,
            "order_deadline": order.order_deadline,
            "order_status": order.paid
            }]
        }
        return response