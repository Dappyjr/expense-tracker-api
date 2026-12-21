from fastapi import APIRouter, HTTPException

from app.schemas.expense import Expense
from app.services import expense_service


router = APIRouter(prefix="/expenses", tags=["Expenses"])


'''GET - Retrieve all expenses'''
@router.get("")
def get_expenses():
    
    return expense_service.get_all_expenses()
    
    
'''POST - Create expense'''
@router.post("", status_code=201)
def add_expense(expense: Expense):
    
    result = expense_service.create_expense(expense)
    
    if result is None:
        raise HTTPException(status_code=409, detail="Expense ID already exists")
        
        
    return {"message": "Expense added successfully", "expense": result}
    
    
'''PUT - Update expense'''
@router.put("/{expense_id}")
def update_expense(expense_id: int, expense: Expense):
    
    result = expense_service.update_expense(expense_id, expense)
    if result is None:
        raise HTTPException(status_code=404, detail="Expense not found")
        
    return {"message": "Expense updated successfully", "expense": result}
    
    
''' DELETE - Delete expense'''
@router.delete("/{expense_id}")
def delete_expense(expense_id: int):
    
    result = expense_service.delete_expense(expense_id)
    
    if result is None:
        raise HTTPException(status_code=404, detail="Expense not found")
        
        
    return {"message": "Expense deleted successfully", "expense": result}                        
