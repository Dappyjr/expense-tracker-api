from app.schemas.expense import ExpenseCreate


'''Temporary in-memory storage'''
expenses = []

'''ID counter'''
next_expense_id = 1


'''Retrieve all expenses'''
def get_all_expenses():

    return expenses


'''Create expense'''
def create_expense(expense: ExpenseCreate):

    global next_expense_id

    new_expense = {
        "id": next_expense_id,
        "title": expense.title,
        "amount": expense.amount
    }

    expenses.append(new_expense)

    next_expense_id += 1

    return new_expense


'''Update expense'''
def update_expense(
    expense_id: int,
    updated_expense: ExpenseCreate
):

    for index, expense in enumerate(expenses):

        if expense["id"] == expense_id:

            expenses[index] = {
                "id": expense_id,
                "title": updated_expense.title,
                "amount": updated_expense.amount
            }

            return expenses[index]

    return None


'''Delete expense'''
def delete_expense(expense_id: int):

    for index, expense in enumerate(expenses):

        if expense["id"] == expense_id:

            return expenses.pop(index)

    return None
