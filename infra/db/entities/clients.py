from __future__ import annotations
from infra.db.entities.orders import Orders

from typing import List
from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from infra.db.settings.base import Base


class Clients(Base):
    __tablename__ = "clients"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    last_name: Mapped[str] = mapped_column(String, nullable=False)
    phone: Mapped[str] = mapped_column(String, nullable=False)

    orders: Mapped[List["Orders"]] = relationship(
        "Orders",                      
        back_populates="client",       
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"Clients [id={self.id}, first_name={self.name}]"