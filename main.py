from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Expense(BaseModel):
    product: str
    price: int

@app.get("/")
def home():
    return {"message": "expense tracker is sentient"}

expenses = [{"product": "condoms","price": 100},
            {"product": "icecream","price": 150},
            {"product": "perfume","price": 300},
            {"product": "chocolate","price": 200},]

@app.get("/expenses")
def get_expenses():
    return expenses

@app.post("/expenses", status_code=201)
def add_expenses(expense: Expense):
    expenses.append(expense.model_dump()) 
    return expense


@app.get("/expenses/average")
def average_expense():
    prices = [e["price"] for e in expenses]
    return {"average_price":sum(prices)/len(prices)}

@app.get("/expenses/total")
def total_expense():
    prices = [p["price"] for p in expenses]
    return {"total_price":sum(prices)}

@app.get("/expenses/{expense_id}")
def get_expense(expense_id: int):
    if expense_id < 0 or expense_id >= len(expenses):
        raise HTTPException(status_code=404, detail="Expense not found")
    return expenses[expense_id]

@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id:int):
    if expense_id < 0 or expense_id >= len(expenses):
        raise HTTPException(status_code=404, detail="Expense not found")
    removed = expenses.pop(expense_id)
    return removed
