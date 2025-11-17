import network
import urequests
import time
from machine import Pin

# Wi-Fi setup
ssid = 'NTIG Guest'
password = 'Winston_2016'

station = network.WLAN(network.STA_IF)
station.active(True)
station.connect(ssid, password)

while not station.isconnected():
    pass

print('Connected to WiFi')
print(station.ifconfig())

# Exempeldata
data = {
    "temperature": 23.7,
    "humidity": 58
}

# Skicka till din server (byt URL till din egen)
url = "https://your-server.com/api/data"
response = urequests.post(url, json=data)

print(response.text)
response.close()
