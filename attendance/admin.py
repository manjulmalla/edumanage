"""Admin registration for the attendance app."""
from django.contrib import admin

from .models import Attendance, TeacherAttendance


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    """Admin config for Attendance."""

    list_display = ("student", "course", "date", "status")
    list_filter = ("status", "date", "course")
    search_fields = ("student__user__first_name", "student__student_id")


@admin.register(TeacherAttendance)
class TeacherAttendanceAdmin(admin.ModelAdmin):
    """Admin config for TeacherAttendance."""

    list_display = ("teacher", "date", "status")
    list_filter = ("status", "date")
