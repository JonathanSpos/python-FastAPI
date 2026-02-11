from domain.interfaces.orders.order_updater import OrderUpdaterInterface
from domain.ports.orders_repository import OrdersRepositoryInterface
from datetime import date

class OrderUpdater(OrderUpdaterInterface):
    def __init__(self, orders_repository: OrdersRepositoryInterface):
        self.__orders_repository = orders_repository

    def update(self, order_id: int, new_description: str, order_deadline: date = None):
        self.__validate_order_id(order_id)
        self.__validate_description(new_description)
        self.__validate_order_deadline(order_deadline)

        self.__update_order(order_id, new_description, order_deadline)
    @classmethod
    def __validate_order_id(cls, order_id: int) -> None:
        if order_id is None or order_id <= 0:
            raise ValueError("Identificador Inválido")
    
    
    @classmethod
    def __validate_description(cls, description: str) -> None:
        if len(description.strip()) < 3:
            raise Exception("Descrição muito pequena")
        
    @classmethod
    def __validate_order_deadline(cls, order_deadline: date = None) -> None:
        if order_deadline is None:
            return None
        if order_deadline < date.today():
            raise ValueError("O prazo não pode ser no passado")

        return order_deadline
    
    def __update_order(self, order_id: int, new_description: str, order_deadline: date = None):
        self.__orders_repository.update_order(order_id, new_description, order_deadline)
    

    