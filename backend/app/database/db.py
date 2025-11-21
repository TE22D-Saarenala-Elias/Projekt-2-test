# ...existing code...
from pymongo import MongoClient
from .. import env

# Use synchronous pymongo client for simplicity with FastAPI sync endpoints
client = MongoClient(env.DB_URL)
db = client["esp32_db"]
collection = db["sensor_data"]
# ...existing code...