"""Models for the departments app."""
from django.db import models
from django.utils.translation import gettext_lazy as _


class Department(models.Model):
    """Academic department."""

    code = models.CharField(_("code"), max_length=10, unique=True)
    name = models.CharField(_("name"), max_length=100)
    description = models.TextField(_("description"), blank=True)
    established_date = models.DateField(_("established date"), null=True, blank=True)
    is_active = models.BooleanField(_("active"), default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]
        verbose_name = _("department")
        verbose_name_plural = _("departments")
        indexes = [models.Index(fields=["code"])]

    def __str__(self):
        return f"{self.name} ({self.code})"

    @property
    def teacher_count(self):
        return self.teachers.count()

    @property
    def course_count(self):
        return self.courses.count()
