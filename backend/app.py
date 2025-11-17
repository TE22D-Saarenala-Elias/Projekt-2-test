from fastapi import FastAPI
from contextlib import asynccontextmanager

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


app.include_router()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(host="0.0.0.0", port=5000, app=app)
