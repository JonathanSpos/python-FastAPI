from infra.db.settings.connection import DBConnectionHandler
from infra.db.entities.orders import Orders as OrdersEntity
from domain.enums.payment_type_enum import PaymentType
from domain.models.orders import Orders
from domain.ports.orders_repository import OrdersRepositoryInterface
from typing import List
from datetime import date

class OrdersRepository(OrdersRepositoryInterface):

    @classmethod
    def insert_order(cls, client_id: int, description: str | None, value: float, payment_type: PaymentType, order_deadline: date, paid=False):
        with DBConnectionHandler() as database:
            try:
                new_registry = OrdersEntity(
                    client_id=client_id,
                    description=description,
                    value=value,
                    payment_type=payment_type,
                    paid=paid,
                    order_deadline=order_deadline
                )
                database.session.add(new_registry)
                database.session.commit()
                database.session.refresh(new_registry)

                return new_registry
            
            except Exception as exception:
                database.session.rollback()
                raise exception 
            
    @classmethod
    def select_order(cls, client_id: int) -> List[Orders]:
        with DBConnectionHandler() as database:
            try:
                orders = (
                    database.session
                    .query(OrdersEntity)
                    .filter(OrdersEntity.client_id == client_id)
                    .order_by(OrdersEntity.id.desc())
                    .all()
                )
                return orders                                                        
            except Exception as exception:
                database.session.rollback()
                raise exception

    @classmethod
    def delete_order(cls, id: int):
        with DBConnectionHandler() as database:
            try:
                order = database.session.get(OrdersEntity, id)
                if order is None:
                    return None
                
                database.session.delete(order)
                database.session.commit()  
            except Exception as exception:
                database.session.rollback()
                raise exception
    
    @classmethod
    def update_order(cls, order_id: int, new_description: str):
        with DBConnectionHandler() as database:
            try:
                order = database.session.get(OrdersEntity, order_id)
                if order is None:
                    return None
                
                order.description = new_description
                database.session.commit()
                database.session.refresh(order)

                return order
            except Exception as exception:
                database.session.rollback()
                raise exception
    
    @classmethod
    def find_by_order_id(cls, order_id: int) -> bool:
        with DBConnectionHandler() as database:
            try:
                order = database.session.get(OrdersEntity, order_id)
                if order is None:
                    return None
                return order
            except Exception as exception:
                raise exception