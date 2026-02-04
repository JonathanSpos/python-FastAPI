from infra.db.settings.connection import DBConnectionHandler
from infra.db.entities.order import Orders as OrdersEntity
from datetime import date

class OrdersRepository:

    @classmethod
    def insert_order(cls, client_id: int, description: str | None, payment_type: str, order_deadline: date, paid=False):
        with DBConnectionHandler() as database:
            try:
                new_registry = OrdersEntity(
                    client_id=client_id,
                    description=description,
                    payment_type=payment_type,
                    paid=paid,
                    order_deadline=order_deadline
                )
                database.session.add(new_registry)
                database.session.commit()
            except Exception as exception:
                database.session.rollback()
                raise exception 
            
    @classmethod
    def select_order(cls, client_id: int):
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

    