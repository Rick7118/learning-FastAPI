from fastapi import FastAPI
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

@app.post("/expenses")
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


