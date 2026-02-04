from __future__ import annotations

from datetime import date
from sqlalchemy import Integer, String, Boolean, Date, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from infra.db.settings.base import Base


class Orders(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    client_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("clients.id"), nullable=False
    )

    description: Mapped[str | None] = mapped_column(String, nullable=True)
    payment_type: Mapped[str] = mapped_column(String, nullable=False)
    paid: Mapped[bool] = mapped_column(Boolean, default=False)
    order_date: Mapped[date] = mapped_column(Date, default=date.today, nullable=False)
    order_deadline: Mapped[date] = mapped_column(Date, nullable=False)

    client: Mapped["Clients"] = relationship(
        "Clients",
        back_populates="orders"
    )

    def __repr__(self):
        return f"Orders [id={self.id}, client_id={self.client_id}, description={self.description}, payment_type={self.payment_type}, paid={self.paid}, order_date={self.order_date}, order_deadline={self.order_deadline}]"