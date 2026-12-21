from fastapi import APIRouter, HTTPException

from app.schemas.expense import (
    ExpenseCreate,
    ExpenseResponse
)

from app.services import expense_service


router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"]
)


# GET - Retrieve all expenses
@router.get(
    "",
    response_model=list[ExpenseResponse]
)
def get_expenses():

    return expense_service.get_all_expenses()


# POST - Create expense
@router.post(
    "",
    status_code=201,
    response_model=ExpenseResponse
)
def add_expense(expense: ExpenseCreate):

    return expense_service.create_expense(expense)


# PUT - Update expense
@router.put(
    "/{expense_id}",
    response_model=ExpenseResponse
)
def update_expense(
    expense_id: int,
    expense: ExpenseCreate
):

    result = expense_service.update_expense(
        expense_id,
        expense
    )

    if result is None:

        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return result


# DELETE - Delete expense
@router.delete("/{expense_id}")
def delete_expense(expense_id: int):

    result = expense_service.delete_expense(expense_id)

    if result is None:

        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return {
        "message": "Expense deleted successfully",
        "expense": result
    }
