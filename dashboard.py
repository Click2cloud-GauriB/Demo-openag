import os
import django
import json
import paho.mqtt.client as mqtt

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "app.settings")
django.setup()

from django.apps import apps
from app.models import EnvironmentModel

def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())
        print("Received:", data)

        # 1?? Save to DB (already working)
        EnvironmentModel.objects.create(
            state={
                "sensor": {
                    "reported": data
                }
            }
        )

        # 2?? ?? UPDATE LIVE DASHBOARD STATE
        # app_config = apps.get_app_config("app")
        # coordinator = getattr(app_config, "coordinator", None)
        # 
        # if coordinator:
        #     # Get current state dict
        #     current_state = coordinator.state.get()
        # 
        #     # Update sensor values
        #     current_state["sensor"]["reported"].update(data)
        # 
        #     # Push updated state back
        #     coordinator.state.set(current_state)
        # 
        #     print("? Dashboard state updated")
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