from app.schemas.expense import Expense


'''Temporary in-memory storage'''
expenses = []


'''Retrieve all expenses'''
def get_all_expenses():
    return expenses
    
    
'''Create expense'''
def create_expense(expense: Expense):
    
    '''Prevent duplicate ID'S'''
    for existing_expense in expenses:
        if existing_expense["id"] == expense.id:
            return None
            
    expenses.append(expense.model_dump())
    
    return expense
    
    
''' Update expense'''
def update_expense(expense_id: int, updated_expense: Expense):
    
    for index, expense in enumerate(expenses):
        
        if expense["id"] == expense_id:
            
            updated_data = updated_expense.model_dump()
            updated_data["id"] = expense_id
            
            expenses[index] = updated_data
            
            return updated_data
            
    return None
    
    
'''Delete expense'''
def delete_expense(expense_id: int):
    
    for index, expense in enumerate(expenses):
        
        if expense["id"] == expense_id:
            
            return expenses.pop(index)
            
    return None                   
        
                    
