"""Apps configuration for examinations."""
from django.apps import AppConfig


class ExaminationsConfig(AppConfig):
    """Configuration for the examinations app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "examinations"
    verbose_name = "Examinations"
