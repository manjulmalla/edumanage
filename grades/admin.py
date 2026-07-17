"""Admin registration for the grades app."""
from django.contrib import admin

from .models import Grade


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    """Admin config for Grade."""

    list_display = (
        "student", "course", "exam", "marks_obtained",
        "grade_letter", "gpa", "is_published",
    )
    list_filter = ("is_published", "course")
    search_fields = ("student__user__first_name", "course__code")
