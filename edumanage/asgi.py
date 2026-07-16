"""ASGI config for EduManage."""
import os

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "edumanage.settings")
application = get_asgi_application()
