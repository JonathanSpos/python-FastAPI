from domain.interfaces.orders.order_finder import OrderFinderInterface
from domain.ports.orders_repository import OrdersRepositoryInterface
from domain.ports.clients_repository import ClientsRepositoryInterface
from domain.models.orders import Orders
from errors.types import HttpBadRequestError, HttpNotFoundError
from typing import Dict, List


class OrderFinder(OrderFinderInterface):
    def __init__(self, orders_repository: OrdersRepositoryInterface, clients_repository: ClientsRepositoryInterface):
        self.__orders_repository = orders_repository
        self.__clients_repository = clients_repository

    def find(self, client_id: int) -> Dict:
        self.__validate_client_id(client_id)
        self.__validate_client(client_id)

        orders = self.__search_order(client_id)
        response = self.__format_response(orders)
        return response

    @classmethod
    def __validate_client_id(cls, client_id: int) -> None:
        if client_id <= 0:
            raise HttpBadRequestError("Identificador inválido para a busca, somente números positivos são aceitos")
        
    def __validate_client(self, client_id: int) -> bool:
        if self.__clients_repository.find_by_id(client_id) is None:
            raise HttpNotFoundError("Cliente não encontrado")
        return True
    
    def __search_order(self, client_id: int) -> List[Orders]:
        orders = self.__orders_repository.select_order(client_id)
        if orders == []:
            raise HttpNotFoundError("Pedido não encontrado")
        return orders
    
    @classmethod
    def __format_response(cls, orders: List[Orders]) -> Dict:
        attributes = []
        for order in orders:
            attributes.append({"id": order.id, "client_id": order.client_id, "description": order.description, "order_status": order.paid, "order_value": order.value, "order_payment_type": order.payment_type, "order_deadline": order.order_deadline, "order_date": order.order_date})
        
        response = {
            "type": "Orders",
            "count": len(orders),
            "attributes": attributes
        }
        return response