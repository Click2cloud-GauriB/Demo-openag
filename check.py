import os
import django

# Step 1: Set settings module
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "app.settings")

# Step 2: Setup Django
django.setup()

# Now safe to import models
from app.models import EnvironmentModel

# Test query
for e in EnvironmentModel.objects.all().order_by('-id')[:5]:
    print(e.state)