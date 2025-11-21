# ...existing code...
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

# Change this to your server address (replace 192.168.1.100 with your server IP or domain)
url = "http://192.168.1.100:5000/api/data"
response = urequests.post(url, json=data)

print(response.text)
response.close()
# ...existing code...