"""
ASGI config for citizen_polling project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'citizen_polling.settings')

application = get_asgi_application()
