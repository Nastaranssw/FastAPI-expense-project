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