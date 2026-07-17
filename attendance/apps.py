"""Apps configuration for attendance."""
from django.apps import AppConfig


class AttendanceConfig(AppConfig):
    """Configuration for the attendance app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "attendance"
    verbose_name = "Attendance"
