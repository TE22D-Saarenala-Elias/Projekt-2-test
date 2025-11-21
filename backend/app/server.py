from fastapi import FastAPI
from pydantic import BaseModel
from pymongo import MongoClient

# ----- MongoDB Connection -----
client = MongoClient("mongodb+srv://eliassaarenala_db_user:12345@cluster0.3q8wfmq.mongodb.net/?appName=Cluster0")
db = client["esp32_database"]
collection = db["sensor_data"]

# ----- FastAPI App -----
app = FastAPI()

class SensorData(BaseModel):
    temperature: float
    humidity: float


@app.get("/")
def root():
    return {"message": "ESP32 MongoDB API is running 🚀"}


@app.post("/api/data")
def receive_data(data: SensorData):
    document = data.model_dump()
    collection.insert_one(document)
    return {"status": "success", "data": document}