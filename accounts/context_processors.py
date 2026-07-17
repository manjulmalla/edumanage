"""Context processors for the accounts app."""
from django.conf import settings


def global_context(request):
    """Inject global values used across templates."""
    return {
        "SITE_NAME": "EduManage",
        "DEBUG": settings.DEBUG,
    }
