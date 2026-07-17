"""Admin registration for the notices app."""
from django.contrib import admin

from .models import Notice, Notification


@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    """Admin config for Notice."""

    list_display = ("title", "audience", "is_important", "created_at")
    list_filter = ("audience", "is_important")
    search_fields = ("title", "content")


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    """Admin config for Notification."""

    list_display = ("recipient", "title", "notification_type", "is_read")
    list_filter = ("notification_type", "is_read")
