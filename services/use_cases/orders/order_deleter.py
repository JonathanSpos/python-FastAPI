from domain.ports.orders_repository import OrdersRepositoryInterface
from domain.interfaces.orders.order_deleter import OrderDeleterInterface
from errors.types import HttpBadRequestError, HttpNotFoundError

class OrderDeleter(OrderDeleterInterface):
    def __init__(self, orders_repository: OrdersRepositoryInterface):
        self.__orders_repository = orders_repository

    def delete(self, id: int):
        self.__validate_id(id)
        self.__validate_order(id)
        self.__delete_order(id)
        
    @classmethod
    def __validate_id(cls, id: int) -> None:
        if id <= 0:
            raise HttpBadRequestError("Identificador deve ser positivo")
        
    def __validate_order(self, order_id: int) -> None:
        if self.__orders_repository.find_by_order_id(order_id) is None:
            raise HttpNotFoundError("Pedido não encontrado")
        
    def __delete_order(self, id: int) -> None:
        self.__orders_repository.delete_order(id)
        
        