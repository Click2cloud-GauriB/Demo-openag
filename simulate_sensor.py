# import json
# import time
# import paho.mqtt.client as mqtt
#
# client = mqtt.Client()
# client.connect("localhost", 1883)
#
# while True:
#     data = {
#         "event": "sensor",
#         "air_temperature_celsius": 25,
#         "air_humidity_percent": 60,
#         "air_carbon_dioxide_ppm": 420
#     }
#
#     client.publish("openag/sensors", json.dumps(data))
#     print("Sent:", data)
#
#     time.sleep(20)


import json
import time
import random
import paho.mqtt.client as mqtt

client = mqtt.Client()
client.connect("localhost", 1883)

while True:
    data = {
        "event": "sensor",
        "air_temperature_celsius": round(random.uniform(18, 35), 2),
        "air_humidity_percent": round(random.uniform(30, 90), 2),
        "air_carbon_dioxide_ppm": random.randint(350, 1000)
    }

    client.publish("openag/sensors", json.dumps(data))
    print("Sent:", data)

    time.sleep(20)