"""Admin registration for the courses app."""
from django.contrib import admin

from .models import Course


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    """Admin config for Course."""

    list_display = (
        "code", "title", "department", "teacher", "credit_hours",
        "semester", "academic_year",
    )
    list_filter = ("department", "semester", "academic_year", "is_active")
    search_fields = ("code", "title", "semester")
