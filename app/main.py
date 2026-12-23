from fastapi import FastAPI

from app.routers import expense


'''Initialize application'''
app = FastAPI(
    title="Expense Tracker API",
    description="A RESTful API for managing personal expenses",
    version="1.0.0"
)


'''Register expense routes'''
app.include_router(expense.router)


'''Home endpoint'''
@app.get("/")
def home():

    return {
        "message": "Welcome to Expense Tracker API",
        "version": "1.0.0"
    }
