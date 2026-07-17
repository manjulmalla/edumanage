"""Apps configuration for fees."""
from django.apps import AppConfig


class FeesConfig(AppConfig):
    """Configuration for the fees app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "fees"
    verbose_name = "Fees"
