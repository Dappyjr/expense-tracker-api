from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.expense import Expense
from app.schemas.expense import ExpenseCreate


'''CREATE - Save an expense to MySQL'''
def create_expense(
    db: Session,
    expense: ExpenseCreate
):

    new_expense = Expense(
        title=expense.title,
        amount=expense.amount
    )

    try:
        db.add(new_expense)

        db.commit()

        db.refresh(new_expense)

    except Exception:
        db.rollback()
        raise

    return new_expense


'''READ - Retrieve all expenses'''
def get_all_expenses(db: Session):

    statement = select(Expense).order_by(Expense.id)

    result = db.scalars(statement)

    return result.all()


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

    try:
        db.commit()
        db.refresh(expense)

    except Exception:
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

    except Exception:
        db.rollback()
        raise

    return deleted_data
