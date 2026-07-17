"""Admin registration for the examinations app."""
from django.contrib import admin

from .models import Examination, ExamResult, ExamSchedule


@admin.register(Examination)
class ExaminationAdmin(admin.ModelAdmin):
    """Admin config for Examination."""

    list_display = ("title", "exam_type", "course", "date", "total_marks")
    list_filter = ("exam_type", "date")
    search_fields = ("title", "course__code")


@admin.register(ExamSchedule)
class ExamScheduleAdmin(admin.ModelAdmin):
    """Admin config for ExamSchedule."""

    list_display = ("examination", "course", "date", "hall")


@admin.register(ExamResult)
class ExamResultAdmin(admin.ModelAdmin):
    """Admin config for ExamResult."""

    list_display = ("examination", "student", "obtained_marks")
    search_fields = ("student__user__first_name",)
