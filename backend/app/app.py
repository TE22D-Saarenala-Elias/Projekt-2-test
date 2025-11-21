# ...existing code...
from fastapi import FastAPI
from contextlib import asynccontextmanager
from .routes.pizza import router as pizza_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        yield
    finally:
        pass

app = FastAPI(lifespan=lifespan)



@app.get("/")
def home():
    return "ESP32 MongoDB API is running 🚀"


# Include the API router we added

app.include_router(pizza_router)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(host="172.20.10.5", port=9000, app=app)
# ...existing code...