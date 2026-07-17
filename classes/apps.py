"""Apps configuration for classes."""
from django.apps import AppConfig


class ClassesConfig(AppConfig):
    """Configuration for the classes app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "classes"
    verbose_name = "Classes"
