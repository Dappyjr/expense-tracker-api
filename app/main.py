import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError
from app.routers import expense


'''Initialize application'''
app = FastAPI(
    title="Expense Tracker API",
    description="A RESTful API for managing personal expenses",
    version="1.0.0"
)


logger = logging.getLogger(__name__)


@app.exception_handler(SQLAlchemyError)
async def database_exception_handler(
    request: Request,
    exc: SQLAlchemyError
):

    logger.error(
        "Database operation failed",
        exc_info=(type(exc), exc, exc.__traceback__)
    )

    return JSONResponse(
        status_code=500,
        content={
            "detail": "A database error occurred"
        }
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
