import random
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Body, FastAPI, HTTPException, Path, status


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



@app.get("/prices")
def show_prices_list():
    return default_dict


@app.get("/prices/{user_id}")
def get_expense_by_id(user_id: Annotated[int, Path(description="enter your id for show your data")]):
    if user_id in default_dict:
        return default_dict[user_id]
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="This id not found")

