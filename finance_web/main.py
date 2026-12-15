from fastapi import FastAPI
import json
from pydantic import BaseModel
app = FastAPI()
# get message from http://127.0.0.1:8000/docs
# http://127.0.0.1:5500/finance_web/
@app.get("/")
def greet_browser():
    return {"message": "hello Welcome to my Finance Tracker"}

@app.get("/about")
def about_fn():
    return {"message": "This is my Finance Tracker"}

@app.get("/expenses/{serial_no}")
def get_value(serial_no: str):
    with open("data.json", "r") as file:
            loaded_dict = json.load(file)
            return loaded_dict[serial_no]

@app.get("/expenses")
def get_all():
     with open("data.json", "r") as file:
          loaded_dict = json.load(file)
          return loaded_dict
     
class Expenses(BaseModel):
     Expense : int
     Category: str
     Date: str

@app.post("/expenses")
def add_expense(expense: Expenses):
    with open("data.json", "r") as file:
        loaded_dict = json.load(file)

        serial = str(len(loaded_dict) + 1)

        loaded_dict[serial] = {
            "Expense": expense.Expense,
            "Category": expense.Category,
            "Date": expense.Date
        }

    with open("data.json", "w") as file:
        json.dump(loaded_dict, file, indent=4)

    return {
        "message": "Expense added successfully",
        "serial_no": serial
    }
