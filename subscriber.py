import json
import sqlite3
import paho.mqtt.client as mqtt
from paho.mqtt.enums import CallbackAPIVersion


conn = sqlite3.connect("sensor_data.db")
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS readings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        temperature REAL,
        humidity REAL,
        recorded_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
""")
conn.commit()



def on_connect(client, userdata, flags, rc, properties=None):
    print("Connected, rc:", rc)
    client.subscribe("iot/lab/sensor")



def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())
        
       
        cursor.execute(
            "INSERT INTO readings (temperature, humidity) VALUES (?, ?)",
            (data["temperature"], data["humidity"])
        )
        conn.commit()
        print("Stored:", data)
    except Exception as e:
        print("Error processing message:", e)


client = mqtt.Client(CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message

print("Connecting to HiveMQ broker...")
client.connect("broker.hivemq.com", 1883, 60)

# Start the network loop to listen for incoming data
client.loop_forever()
