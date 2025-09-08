import os
from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "addserver.settings")

# Django's ASGI application
application = get_asgi_application()

# Vercel expects `app` or `handler`
app = application
