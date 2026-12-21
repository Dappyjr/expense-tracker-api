from pydantic import BaseModel, Field, ConfigDict


'''Schema for creating expenses'''
class ExpenseCreate(BaseModel):

    title: str = Field(
        min_length=3,
        max_length=100
    )

    amount: float = Field(gt=0)


'''Schema for returning expenses'''
class ExpenseResponse(ExpenseCreate):

    id: int

    model_config = ConfigDict(from_attributes=True)
