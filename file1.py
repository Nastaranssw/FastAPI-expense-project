


from fastapi import Body, FastAPI, HTTPException, Path, status


@asynccontextmanager
async def life_span(app: FastAPI):
    print(" * application startup * ")
    yield
    print(" * application shutdown * ")

app = FastAPI(lifespan=life_span)
