"""Models for the teachers app."""
from django.db import models
from django.utils.translation import gettext_lazy as _

from accounts.models import User
from departments.models import Department


class Teacher(models.Model):
    """Teacher profile linked to a user account."""

    GENDER_CHOICES = [
        ("male", _("Male")),
        ("female", _("Female")),
        ("other", _("Other")),
    ]

    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="teacher_profile"
    )
    teacher_id = models.CharField(_("teacher ID"), max_length=20, unique=True)
    department = models.ForeignKey(
        Department, on_delete=models.SET_NULL, null=True,
        related_name="teachers",
    )
    qualification = models.CharField(_("qualification"), max_length=100, blank=True)
    experience_years = models.PositiveIntegerField(_("experience"), default=0)
    joining_date = models.DateField(_("joining date"), null=True, blank=True)
    salary = models.DecimalField(
        _("salary"), max_digits=12, decimal_places=2, default=0
    )
    gender = models.CharField(
        _("gender"), max_length=10, choices=GENDER_CHOICES, blank=True
    )
    date_of_birth = models.DateField(_("date of birth"), null=True, blank=True)
    emergency_contact = models.CharField(
        _("emergency contact"), max_length=20, blank=True
    )
    is_active = models.BooleanField(_("active"), default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["user__first_name", "user__last_name"]
        verbose_name = _("teacher")
        verbose_name_plural = _("teachers")
        indexes = [models.Index(fields=["teacher_id"])]

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.teacher_id})"

    @property
    def full_name(self):
        return self.user.get_full_name()

    @property
    def course_count(self):
        return self.courses.count()
