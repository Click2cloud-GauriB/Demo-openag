import json
import paho.mqtt.client as mqtt
from django import setup
import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "app.settings")
setup()

from app.models import EnvironmentModel

def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())
        print("Received:", data)

        # Create environment entry
        EnvironmentModel.objects.create(
            state={
                "sensor": {
                    "reported": data
                }
            }
        )

    except Exception as e:
        print("Error:", e)

client = mqtt.Client()
client.connect("localhost", 1883)
client.subscribe("#")

client.on_message = on_message

print("Listening to MQTT...")
client.loop_forever()