from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, Integer, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.database.connection import Base


class Expense(Base):

    __tablename__ = "expenses"

    # Primary key
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # Expense title
    title: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    # Expense amount
    amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False
    )
    category: Mapped[str | None] = mapped_column(String(50), nullable=True)

    # Creation timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )

    def __repr__(self):
        return (
            f"Expense(id={self.id}, "
            f"title='{self.title}', "
            f"amount={self.amount})"
        )
