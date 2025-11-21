import network
import time
import json
import urequests
from pymongo import MongoClient

# Atlas Data API settings (replace placeholders)


client = MongoClient("mongodb+srv://eliassaarenala_db_user:12345@cluster0.3q8wfmq.mongodb.net/?appName=Cluster0")
db = client["esp32_database"]
collection = db["sensor_data"]

# Wi-Fi credentials
SSID = "Elias iPhone"
PASSWORD = "Elias2006"


def connect_wifi(ssid, password, timeout=20):
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect('Elias iPhone', 'Elias2006')
    
    print("Connecting to WiFi...")
    for i in range(20):
        if wlan.isconnected():
            break
        print(".", end="")
        time.sleep(1)
    
    
    if not wlan.isconnected():
        wlan.connect(ssid, password)
        start = time.time()
        while not wlan.isconnected():
            if time.time() - start > timeout:
                raise RuntimeError("WiFi connection timeout")
            time.sleep(0.5)
    print("WiFi connected, IP:", wlan.ifconfig()[0])
    return wlan

    

def main_loop():
    connect_wifi(SSID, PASSWORD)

    while True:
        # Replace below with real sensor reads
        temp = 23.7
        hum = 58

        # Build document; use epoch timestamp to avoid timezone issues
        doc = {
            "temperature": temp,
            "humidity": hum,
            "ts": int(time.time())
        }

        collection.insert_one(doc)
        
        print("Inserted document:", doc)

        # wait before next reading
        time.sleep(30)

if __name__ == "__forsok1__":
    try:
        main_loop()
    except Exception as e:
        print("Fatal error:", e)
