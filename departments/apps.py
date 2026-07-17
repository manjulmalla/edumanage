"""Apps configuration for departments."""
from django.apps import AppConfig


class DepartmentsConfig(AppConfig):
    """Configuration for the departments app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "departments"
    verbose_name = "Departments"
