"""Apps configuration for grades."""
from django.apps import AppConfig


class GradesConfig(AppConfig):
    """Configuration for the grades app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "grades"
    verbose_name = "Grades"
