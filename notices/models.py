"""Models for the notices and notifications apps."""
from django.db import models
from django.utils.translation import gettext_lazy as _

from accounts.models import User


class Notice(models.Model):
    """A notice posted on the notice board."""

    AUDIENCE_CHOICES = [
        ("all", _("Everyone")),
        ("students", _("Students")),
        ("teachers", _("Teachers")),
        ("staff", _("Staff")),
    ]

    title = models.CharField(_("title"), max_length=200)
    content = models.TextField(_("content"))
    audience = models.CharField(
        _("audience"), max_length=15, choices=AUDIENCE_CHOICES, default="all"
    )
    attachment = models.FileField(
        _("attachment"), upload_to="notices/attachments/",
        blank=True, null=True,
    )
    posted_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True,
        related_name="notices",
    )
    is_important = models.BooleanField(_("important"), default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = _("notice")
        verbose_name_plural = _("notices")

    def __str__(self):
        return self.title


class Notification(models.Model):
    """In-app notification for a user."""

    TYPE_CHOICES = [
        ("assignment", _("Assignment")),
        ("exam", _("Exam")),
        ("fee", _("Fee")),
        ("attendance", _("Attendance")),
        ("notice", _("Notice")),
        ("general", _("General")),
    ]

    recipient = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="notifications"
    )
    notification_type = models.CharField(
        _("type"), max_length=15, choices=TYPE_CHOICES, default="general"
    )
    title = models.CharField(_("title"), max_length=200)
    message = models.TextField(_("message"), blank=True)
    is_read = models.BooleanField(_("read"), default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = _("notification")
        verbose_name_plural = _("notifications")

    def __str__(self):
        return f"{self.recipient} - {self.title}"
