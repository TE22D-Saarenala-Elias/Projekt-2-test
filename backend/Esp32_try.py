import network
import time
import json
import urequests

# Wi-Fi credentials
SSID = "NTIG Guest"
PASSWORD = "Winston_2016"

# Atlas Data API settings (replace placeholders)
DATA_API_URL = "mongodb+srv://eliassaarenala_db_user:12345@cluster0.3q8wfmq.mongodb.net/?appName=Cluster0"
API_KEY = "8154b2a9-ecf3-4563-9f97-6befa307d476"

DATA_SOURCE = "Cluster0"   # your cluster name
DATABASE = "esp32_db"     # your DB name
COLLECTION = "sensor_data"  # your collection name

def connect_wifi(ssid, password, timeout=20):
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    if not wlan.isconnected():
        wlan.connect(ssid, password)
        start = time.time()
        while not wlan.isconnected():
            if time.time() - start > timeout:
                raise RuntimeError("WiFi connection timeout")
            time.sleep(0.5)
    print("WiFi connected, IP:", wlan.ifconfig()[0])
    return wlan

def send_to_atlas(doc, retries=3, backoff=2):
    headers = {
        "Content-Type": "application/json",
        "api-key": API_KEY
    }
    payload = {
        "dataSource": DATA_SOURCE,
        "database": DATABASE,
        "collection": COLLECTION,
        "document": doc
    }
    body = json.dumps(payload)
    for attempt in range(1, retries + 1):
        try:
            resp = urequests.post(DATA_API_URL, data=body, headers=headers)
            status = getattr(resp, "status_code", None) or getattr(resp, "status", None)
            text = resp.text
            resp.close()
            print("Atlas response:", status, text)
            return True
        except Exception as e:
            print("POST failed (attempt", attempt, "):", e)
            time.sleep(backoff * attempt)
    return False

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

        ok = send_to_atlas(doc)
        if not ok:
            print("Failed to send to Atlas after retries")

        # wait before next reading
        time.sleep(10)

if __name__ == "__main__":
    try:
        main_loop()
    except Exception as e:
        print("Fatal error:", e)