"""
WSGI config for citizen_polling project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'citizen_polling.settings')

application = get_wsgi_application()
