"""Admin registration for the assignments app."""
from django.contrib import admin

from .models import Assignment, Submission


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    """Admin config for Assignment."""

    list_display = ("title", "course", "teacher", "deadline", "max_marks")
    list_filter = ("course",)
    search_fields = ("title", "course__code")


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    """Admin config for Submission."""

    list_display = ("student", "assignment", "marks", "is_graded")
    list_filter = ("is_graded",)
    search_fields = ("student__user__first_name", "assignment__title")
