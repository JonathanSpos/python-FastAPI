from __future__ import annotations

from decimal import Decimal
from datetime import date
from sqlalchemy import Integer, String, Boolean, Date, DECIMAL, ForeignKey, Enum 
from sqlalchemy.orm import Mapped, mapped_column, relationship
from infra.db.settings.base import Base
from domain.enums.payment_type_enum import PaymentType


class Orders(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    client_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("clients.id"), nullable=False
    )

    description: Mapped[str | None] = mapped_column(String, nullable=True)
    value: Mapped[Decimal] = mapped_column(DECIMAL(precision=10, scale=2), nullable=False)
    payment_type: Mapped[PaymentType] = mapped_column(Enum(PaymentType, name="payment_type_name"), nullable=False)
    paid: Mapped[bool] = mapped_column(Boolean, default=False)
    order_date: Mapped[date] = mapped_column(Date, default=date.today, nullable=False)
    order_deadline: Mapped[date] = mapped_column(Date, nullable=False)

    client: Mapped["Clients"] = relationship(
        "Clients",
        back_populates="orders"
    )

    def __repr__(self):
        return f"Orders [id={self.id}, client_id={self.client_id}, description={self.description}, payment_type={self.payment_type}, paid={self.paid}, value={self.value}, order_date={self.order_date}, order_deadline={self.order_deadline}]"