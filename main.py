from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Backend Journey API")


class ExpenseCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    amount: float = Field(..., gt=0)
    category: str = "general"


@app.post("/expenses", status_code=201)
def create_expense(expense: ExpenseCreate):
    return {
        "message": "Expense created",
        "data": expense.model_dump(),
    }