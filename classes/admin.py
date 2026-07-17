"""Admin registration for the classes app."""
from django.contrib import admin

from .models import ClassRoom, Timetable


@admin.register(ClassRoom)
class ClassRoomAdmin(admin.ModelAdmin):
    """Admin config for ClassRoom."""

    list_display = (
        "name", "section", "department", "class_teacher", "academic_year"
    )
    list_filter = ("department", "academic_year", "is_active")
    search_fields = ("name", "section", "room_number")


@admin.register(Timetable)
class TimetableAdmin(admin.ModelAdmin):
    """Admin config for Timetable."""

    list_display = ("classroom", "subject", "teacher", "day", "start_time")
    list_filter = ("day",)
    search_fields = ("subject", "classroom__name")
