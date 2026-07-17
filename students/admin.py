"""Admin registration for the students app."""
from django.contrib import admin

from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    """Admin config for Student."""

    list_display = (
        "student_id", "user", "admission_number", "department",
        "roll_number", "is_active",
    )
    list_filter = ("department", "gender", "is_active")
    search_fields = (
        "student_id", "admission_number", "roll_number",
        "user__first_name", "user__last_name",
    )
