"""Models for the students app."""
from django.db import models
from django.utils.translation import gettext_lazy as _

from accounts.models import User
from classes.models import ClassRoom
from departments.models import Department


class Student(models.Model):
    """Student profile linked to a user account."""

    GENDER_CHOICES = [
        ("male", _("Male")),
        ("female", _("Female")),
        ("other", _("Other")),
    ]
    BLOOD_GROUPS = [
        ("A+", "A+"), ("A-", "A-"), ("B+", "B+"), ("B-", "B-"),
        ("AB+", "AB+"), ("AB-", "AB-"), ("O+", "O+"), ("O-", "O-"),
    ]

    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="student_profile"
    )
    student_id = models.CharField(_("student ID"), max_length=20, unique=True)
    admission_number = models.CharField(
        _("admission number"), max_length=30, unique=True
    )
    roll_number = models.CharField(_("roll number"), max_length=20, blank=True)
    department = models.ForeignKey(
        Department, on_delete=models.SET_NULL, null=True,
        related_name="students",
    )
    classroom = models.ForeignKey(
        ClassRoom, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="students",
    )
    date_of_birth = models.DateField(_("date of birth"), null=True, blank=True)
    gender = models.CharField(
        _("gender"), max_length=10, choices=GENDER_CHOICES, blank=True
    )
    blood_group = models.CharField(
        _("blood group"), max_length=5, choices=BLOOD_GROUPS, blank=True
    )
    address = models.TextField(_("address"), blank=True)
    guardian_name = models.CharField(_("guardian name"), max_length=100, blank=True)
    guardian_relation = models.CharField(
        _("guardian relation"), max_length=30, blank=True
    )
    guardian_phone = models.CharField(
        _("guardian phone"), max_length=20, blank=True
    )
    guardian_email = models.EmailField(_("guardian email"), blank=True)
    emergency_contact = models.CharField(
        _("emergency contact"), max_length=20, blank=True
    )
    academic_history = models.TextField(_("academic history"), blank=True)
    admission_date = models.DateField(_("admission date"), null=True, blank=True)
    is_active = models.BooleanField(_("active"), default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["roll_number", "user__first_name"]
        verbose_name = _("student")
        verbose_name_plural = _("students")
        indexes = [
            models.Index(fields=["student_id"]),
            models.Index(fields=["admission_number"]),
        ]

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.student_id})"

    @property
    def full_name(self):
        return self.user.get_full_name()

    @property
    def current_gpa(self):
        from grades.models import Grade

        latest = (
            Grade.objects.filter(student=self, is_published=True)
            .order_by("-exam__date")
            .first()
        )
        return latest.gpa if latest else None
