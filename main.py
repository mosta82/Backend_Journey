import json
from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Backend Journey API")
DATA_FILE = Path("expenses.json")


class ExpenseCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    amount: float = Field(..., gt=0)
    category: str = "general"


def load_expenses() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_expenses(expenses: list[dict]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=2)


@app.get("/expenses")
def get_expenses():
    expenses = load_expenses()
    return {"count": len(expenses), "items": expenses}


@app.post("/expenses", status_code=201)
def create_expense(expense: ExpenseCreate):
    expenses = load_expenses()
    new_item = expense.model_dump()
    expenses.append(new_item)
    save_expenses(expenses)
    return {"message": "Expense saved", "data": new_item}