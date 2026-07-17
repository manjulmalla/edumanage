"""Admin registration for the teachers app."""
from django.contrib import admin

from .models import Teacher


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    """Admin config for Teacher."""

    list_display = ("teacher_id", "user", "department", "salary", "is_active")
    list_filter = ("department", "is_active", "gender")
    search_fields = ("teacher_id", "user__first_name", "user__last_name")
