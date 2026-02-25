from infra.db.repositories.orders_repository import OrdersRepository
from infra.db.repositories.clients_repository import ClientsRepository


from services.use_cases.orders.order_finder import OrderFinder
from services.use_cases.orders.order_creator import OrderCreator
from services.use_cases.orders.order_updater import OrderUpdater
from services.use_cases.orders.order_deleter import OrderDeleter

class OrdersContainer:
    def __init__(self) -> None:
        self._repo = OrdersRepository()
        self._clients_repo = ClientsRepository()
    
    def orders_repo(self) -> OrdersRepository:
        return self._repo
    
    def clients_repo(self) -> ClientsRepository:
        return self._clients_repo

    def creator(self) -> OrderCreator:
        return OrderCreator(self.orders_repo(), self.clients_repo())
    
    def updater(self) -> OrderUpdater:
        return OrderUpdater(self.orders_repo())
    
    def deleter(self) -> OrderDeleter:
        return OrderDeleter(self.orders_repo())
    
    def finder(self) -> OrderFinder: 
        return OrderFinder(self.orders_repo(), self.clients_repo())

orders_container = OrdersContainer()

def get_order_creator() -> OrderCreator:
    return orders_container.creator()

def get_order_updater() -> OrderUpdater:
    return orders_container.updater()

def get_order_deleter() -> OrderDeleter:
    return orders_container.deleter()

def get_order_finder() -> OrderFinder:
    return orders_container.finder()