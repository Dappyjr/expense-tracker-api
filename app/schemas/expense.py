from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field, ConfigDict


'''Schema for creating an expense'''
class ExpenseCreate(BaseModel):

    title: str = Field(
        min_length=3,
        max_length=100
    )

    amount: Decimal = Field(
        gt=0,
        max_digits=12,
        decimal_places=2
    )
    
    category: str | None = Field(
        default=None,
        min_length=3,
        max_length=50
    )


'''Schema for returning an expense'''
class ExpenseResponse(ExpenseCreate):

    id: int

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )
