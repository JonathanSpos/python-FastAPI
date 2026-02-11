from domain.ports.orders_repository import OrdersRepositoryInterface
from domain.interfaces.orders.order_deleter import OrderDeleterInterface

class OrderDeleter(OrderDeleterInterface):
    def __init__(self, orders_repository: OrdersRepositoryInterface):
        self.__orders_repository = orders_repository

    def delete(self, id: int):
        self.__validate_id(id)
        self.__delete_order(id)
        
    @classmethod
    def __validate_id(cls, id: int) -> None:
        if id is None or id <= 0:
            raise ValueError("Identificador inválido")
        
    def __delete_order(self, id: int) -> None:
        self.__orders_repository.delete_order(id)
        
        