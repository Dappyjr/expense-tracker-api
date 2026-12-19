"""main.py"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

"""Initialize FastAPI.."""
app = FastAPI()

""" Temporary storage"""
expenses = []

""" Expense Model"""
class Expense(BaseModel):
    id: int
    title: str
    amount: float = Field(gt=0)
    
    """ Home Endpoint"""
@app.get("/")
def home():
    return{"message": "Welcome to Expense Tracker API"}


'''GET Endpoint - View Expense'''
@app.get("/expenses")
def get_expenses():
    return expenses
    
    
''' POST Endpoint - Add Expense'''
@app.post("/expenses", status_code=201)
def add_expense(expense: Expense):
    expenses.append(expense.model_dump())
    return {"message": "Expense added successfully","expense": expense}
        

'''PUT Endpoint - Update Expense'''
@app.put("/expenses/{expense_id}")
def update_expense(expense_id: int, updated_expense: Expense):
    
    for index, expense in enumerate(expenses):
        if expense["id"] == expense_id:
            
            expenses[index] = updated_expense.model_dump()
            expenses[index]["id"] = expense_id
            
            return{"message": "Expense updated successfully", "expense": expenses[index]}
    
    raise HTTPException(status_code=404, detail="Expense not found")        


''' DELETE Endpoint - Delete Expense'''
@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    
    for index, expense in enumerate(expenses):
        
        if expense["id"] == expense_id:
            
            deleted_expense = expenses.pop(index)
            
            return{"message": "Expense deleted successfully", "expense": deleted_expense}
            
    raise HTTPException(status_code=404, detail="Expense not found")        
