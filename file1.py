import random
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import FastAPI, HTTPException, Path, status

from expense_models import ExpenseCreated, ExpenseResponse, ExpenseUpdate


@asynccontextmanager
async def life_span(app: FastAPI):
    print(" * application startup * ")
    yield
    print(" * application shutdown * ")

app = FastAPI(lifespan=life_span)

default_dict = {
    26: {"description": "coffee for breakfast", "amount": 350000.0},
    17: {"description": "soccer sneakers", "amount": 8500000.0}
}


@app.get("/prices", response_model= list[ExpenseResponse])
def show_prices_list():
    return [
        {"id": user_id, **expense}
        for user_id, expense in default_dict.items()
    ]


@app.get("/prices/{user_id}", response_model= ExpenseResponse)
def get_expense_by_id(user_id: Annotated[int, Path()]):
    if user_id in default_dict:
        return {"id": user_id, **default_dict[user_id]}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="This id not found")



@app.post("/prices", response_model=ExpenseResponse, status_code=status.HTTP_201_CREATED)
def created_prices(expense : ExpenseCreated):
    new_id = random.randint(10, 1000)
    while new_id in default_dict:
        new_id = random.randint(10, 1000)
    default_dict[new_id] = {"description": expense.description, "amount": expense.amount}
    return {"id": new_id, **default_dict[new_id]}


@app.put("/prices/{user_id}", response_model= ExpenseResponse, status_code=status.HTTP_200_OK)
def update_prices_list(user_id: Annotated[int, Path()], expense : ExpenseUpdate):
    if user_id in default_dict:
        updated_data = expense.model_dump(exclude_unset=True)
        default_dict[user_id].update(updated_data)
        return {"id": user_id, **default_dict[user_id]}

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="This expense not found")


@app.delete("/prices/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_price(user_id: int):
    if user_id in default_dict:
        del default_dict[user_id]
        return
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, detail="This expense not found"
    )
