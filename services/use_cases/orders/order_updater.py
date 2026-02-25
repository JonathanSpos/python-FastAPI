from domain.interfaces.orders.order_updater import OrderUpdaterInterface
from domain.ports.orders_repository import OrdersRepositoryInterface
from errors.types import HttpBadRequestError, HttpNotFoundError
from domain.models.orders import Orders

from typing import Dict, List

class OrderUpdater(OrderUpdaterInterface):
    def __init__(self, orders_repository: OrdersRepositoryInterface):
        self.__orders_repository = orders_repository

    def update(self, order_id: int, new_description: str):
        self.__validate_order_id(order_id)
        self.__validate_description(new_description)
        self.__validate_order(order_id)
        updated_order = self.__orders_repository.update_order(order_id, new_description)
        
        response = self.__format_response(updated_order)
        return response


    @classmethod
    def __validate_order_id(cls, order_id: int) -> None:
        if order_id is None or order_id <= 0:
            raise HttpBadRequestError("Identificador Inválido")
    
    
    @classmethod
    def __validate_description(cls, description: str) -> None:
        if len(description.strip()) < 3:
            raise HttpBadRequestError("Descrição muito pequena")

    def __validate_order(self, order_id: int) -> bool:
        if self.__orders_repository.find_by_order_id(order_id) is None:
            raise HttpNotFoundError("Pedido não encontrado")    
        return True
    
    @classmethod
    def __format_response(cls, order: Orders) -> Dict:
        return {
            "type": "Orders",
            "count": 1,
            "attributes": [{
                "id": order.id,
                "client_id": order.client_id,
                "description": order.description,
                "order_status": order.paid,
                "order_value": order.value,
                "order_payment_type": order.payment_type,
                "order_deadline": order.order_deadline,
                "order_date": order.order_date
            }]
        }

    