from pydantic import BaseModel, Field


class Expense(BaseModel):
    id: int
    title: str = Field(min_length=3)
    amount: float = Field(gt=0)
