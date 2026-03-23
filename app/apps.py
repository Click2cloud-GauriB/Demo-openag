# Import python modules
import os, logging, time, sys

# Import django modules
from django.apps import AppConfig


class CoreConfig(AppConfig):
    name = "app"
    
    def ready(self) -> None:
        # Spawn device thread if enabled
        if os.environ.get("NO_DEVICE") == "true":
            print("\n~~~Running app without device~~~\n")
        else:
            from device.coordinator.manager import CoordinatorManager
    
            self.coordinator = CoordinatorManager()
            self.coordinator.spawn()
