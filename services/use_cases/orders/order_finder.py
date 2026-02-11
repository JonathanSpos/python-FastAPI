from domain.interfaces.orders.order_finder import OrderFinderInterface
from domain.ports.orders_repository import OrdersRepositoryInterface
from domain.models.orders import Orders
from typing import Dict, List

class OrderFinder(OrderFinderInterface):
    def __init__(self, orders_repository: OrdersRepositoryInterface) -> None:
        self.__orders_repository = orders_repository

    def find(self, client_id: int) -> Dict:
        self.__validate_client_id(client_id)

        orders = self.__search_order(client_id)
        response = self.__format_response(orders)
        return response

    @classmethod
    def __validate_client_id(cls, client_id: int) -> None:
        if client_id <= 0:
            raise Exception("Identificador inválido para a busca")
        
    def __search_order(self, client_id: int) -> List[Orders]:
        orders = self.__orders_repository.select_order(client_id)
        if orders == []:
            raise Exception("Pedido não encontrado")
        return orders
    
    @classmethod
    def __format_response(cls, orders: List[Orders]) -> Dict:
        attributes = []
        for order in orders:
            attributes.append({"client_id": order.client_id, "description": order.description, "order_status": order.paid, "order_payment_type": order.payment_type, "order_deadline": order.order_deadline})
        
        response = {
            "type": "Orders",
            "count": len(orders),
            "attributes": attributes
        }
        return response