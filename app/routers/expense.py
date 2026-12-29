from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.routers.auth import oauth2_scheme  # <--- ADD THIS IMPORT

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
    title: str | None = None,
    category: str | None = None,

    min_amount: Decimal | None = Query(
        default=None,
        ge=0
    ),

    max_amount: Decimal | None = Query(
        default=None,
        ge=0
    ),

    limit: int = Query(
        default=10,
        ge=1,
        le=100
    ),

    offset: int = Query(
        default=0,
        ge=0
    ),

    sort_by: str = Query(
        default="id",
        pattern="^(id|amount|created_at)$"
    ),

    sort_order: str = Query(
        default="asc",
        pattern="^(asc|desc)$"
    ),

    db: Session = Depends(get_db)
):

    if (
        min_amount is not None
        and max_amount is not None
        and min_amount > max_amount
    ):
        raise HTTPException(
            status_code=422,
            detail="min_amount cannot exceed max_amount"
        )

    return expense_service.get_all_expenses(
        db=db,
        title=title,
        category=category,
        min_amount=min_amount,
        max_amount=max_amount,
        limit=limit,
        offset=offset,
        sort_by=sort_by,
        sort_order=sort_order
    )        


'''READ ONE'''
@router.get(
    "/{expense_id}",
    response_model=ExpenseResponse
)
def get_expense(
    expense_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme)  # <--- ADDS Authorize button in Swagger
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
