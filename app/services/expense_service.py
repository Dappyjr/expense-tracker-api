from sqlalchemy.exc import SQLAlchemyError
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session
from decimal import Decimal

from app.models.expense import Expense
from app.schemas.expense import ExpenseCreate


'''CREATE - Save an expense to MySQL'''
def create_expense(
    db: Session,
    expense: ExpenseCreate
):

    new_expense = Expense(
        title=expense.title,
        amount=expense.amount,
        category=expense.category
    )

    try:
        db.add(new_expense)

        db.commit()

        db.refresh(new_expense)

    except SQLAlchemyError:
        db.rollback()
        raise

    return new_expense


'''READ - Retrieve all expenses'''


def get_all_expenses(
    db: Session,
    title: str | None = None,
    category: str | None = None,
    min_amount: Decimal | None = None,
    max_amount: Decimal | None = None,
    limit: int = 10,
    offset: int = 0,
    sort_by: str = "id",
    sort_order: str = "asc"
):

    statement = select(Expense)

    '''Filter by title'''
    if title:
        statement = statement.where(
            Expense.title.ilike(f"%{title}%")
        )
    
    '''Filter by category'''
    if category:
        statement = statement.where(
        Expense.category == category
    )    


    '''Filter by minimum amount'''
    if min_amount is not None:
        statement = statement.where(
            Expense.amount >= min_amount
        )

    '''Filter by maximum amount'''
    if max_amount is not None:
        statement = statement.where(
            Expense.amount <= max_amount
        )

    '''Define allowed sorting columns'''
    sorting_columns = {
        "id": Expense.id,
        "amount": Expense.amount,
        "created_at": Expense.created_at
    }

    column = sorting_columns[sort_by]

    '''Apply sorting'''
    if sort_order == "desc":
        statement = statement.order_by(
            column.desc(),
            Expense.id.desc()
        )
    else:
        statement = statement.order_by(
            column.asc(),
            Expense.id.asc()
        )
    statement = statement.offset(offset).limit(limit)
    return db.scalars(statement).all()        


'''READ - Retrieve one expense'''
def get_expense_by_id(
    db: Session,
    expense_id: int
):

    return db.get(Expense, expense_id)


'''UPDATE - Modify an existing expense'''
def update_expense(
    db: Session,
    expense_id: int,
    updated_expense: ExpenseCreate
):

    expense = db.get(Expense, expense_id)

    if expense is None:
        return None

    expense.title = updated_expense.title
    expense.amount = updated_expense.amount
    expense.category = updated_expense.category

    try:
        db.commit()
        db.refresh(expense)

    except SQLAlchemyError:
        db.rollback()
        raise

    return expense


'''DELETE - Remove an expense'''
def delete_expense(
    db: Session,
    expense_id: int
):

    expense = db.get(Expense, expense_id)

    if expense is None:
        return None

    deleted_data = {
        "id": expense.id,
        "title": expense.title,
        "amount": expense.amount
    }

    try:
        db.delete(expense)
        db.commit()

    except SQLAlchemyError:
        db.rollback()
        raise

    return deleted_data
