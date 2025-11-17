from pymongo import AsyncMongoClient
import env

client = AsyncMongoClient(env.DB_URL)
db = client["esp32_db"]
collection = db["sensor_data"]
