import dht, machine, network, time
from umqtt.simple import MQTTClient
import ujson
# --- configuration ---
SSID = "@JMK4's"
PASSWORD = "jawm9014"
BROKER = "broker.hivemq.com"
TOPIC = b"iot/lab/sensor"
CLIENT_ID = "ttgo_lab_kevin"
# --- sensor on GPIO 17 ---
sensor = dht.DHT22(machine.Pin(4))
# --- block A: connect to WiFi ---
def connect_wifi():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect(SSID, PASSWORD)
    while not wlan.isconnected():
         time.sleep(0.1)
    print("Connected:", wlan.ifconfig())
connect_wifi()
# --- block B: connect to the MQTT broker ---
client = MQTTClient(CLIENT_ID, BROKER)
client.connect()
print("Connected to MQTT broker")
# --- block C: read + publish loop ---
while True:
        sensor.measure()
        payload = ujson.dumps({"temperature": sensor.temperature(),
        "humidity": sensor.humidity()})
        client.publish(TOPIC, payload)
        print("Published:", payload)
        time.sleep(0.2)
