"""Apps configuration for notices."""
from django.apps import AppConfig


class NoticesConfig(AppConfig):
    """Configuration for the notices app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "notices"
    verbose_name = "Notices & Notifications"
