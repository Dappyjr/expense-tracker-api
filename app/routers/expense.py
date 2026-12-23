from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from app.database.connection import get_db

from app.schemas.expense import (
    ExpenseCreate,
    ExpenseResponse
)

from app.services import expense_service


router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"]
)


'''CREATE'''
@router.post(
    "",
    status_code=201,
    response_model=ExpenseResponse
)
def add_expense(
    expense: ExpenseCreate,
    db: Session = Depends(get_db)
):

    return expense_service.create_expense(
        db,
        expense
    )


'''READ ALL'''
@router.get(
    "",
    response_model=list[ExpenseResponse]
)
def get_expenses(
    db: Session = Depends(get_db)
):

    return expense_service.get_all_expenses(db)


'''READ ONE'''
@router.get(
    "/{expense_id}",
    response_model=ExpenseResponse
)
def get_expense(
    expense_id: int,
    db: Session = Depends(get_db)
):

    expense = expense_service.get_expense_by_id(
        db,
        expense_id
    )

    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return expense


'''UPDATE'''
@router.put(
    "/{expense_id}",
    response_model=ExpenseResponse
)
def update_expense(
    expense_id: int,
    expense: ExpenseCreate,
    db: Session = Depends(get_db)
):

    result = expense_service.update_expense(
        db,
        expense_id,
        expense
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return result


'''DELETE'''
@router.delete("/{expense_id}")
def delete_expense(
    expense_id: int,
    db: Session = Depends(get_db)
):

    result = expense_service.delete_expense(
        db,
        expense_id
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return {
        "message": "Expense deleted successfully",
        "expense": result
    }
