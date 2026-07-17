"""Models for the attendance app."""
from django.db import models
from django.utils.translation import gettext_lazy as _

from courses.models import Course
from students.models import Student
from teachers.models import Teacher


class Attendance(models.Model):
    """Daily attendance record for a student in a course."""

    STATUS_CHOICES = [
        ("present", _("Present")),
        ("absent", _("Absent")),
        ("late", _("Late")),
        ("leave", _("Leave")),
    ]

    student = models.ForeignKey(
        Student, on_delete=models.CASCADE, related_name="attendances"
    )
    course = models.ForeignKey(
        Course, on_delete=models.SET_NULL, null=True, related_name="attendances"
    )
    teacher = models.ForeignKey(
        Teacher, on_delete=models.SET_NULL, null=True,
        related_name="attendance_records",
    )
    date = models.DateField(_("date"), db_index=True)
    status = models.CharField(
        _("status"), max_length=10, choices=STATUS_CHOICES, default="present"
    )
    remarks = models.CharField(_("remarks"), max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date"]
        verbose_name = _("attendance")
        verbose_name_plural = _("attendances")
        unique_together = ("student", "course", "date")

    def __str__(self):
        return f"{self.student} - {self.date} - {self.status}"

    @classmethod
    def attendance_percentage(cls, student):
        """Return overall attendance percentage for a student."""
        total = cls.objects.filter(student=student).count()
        if not total:
            return 0
        present = cls.objects.filter(
            student=student, status__in=["present", "late"]
        ).count()
        return round((present / total) * 100, 1)


class TeacherAttendance(models.Model):
    """Daily attendance for teachers."""

    teacher = models.ForeignKey(
        Teacher, on_delete=models.CASCADE, related_name="attendances"
    )
    date = models.DateField(_("date"), db_index=True)
    status = models.CharField(
        _("status"), max_length=10, choices=Attendance.STATUS_CHOICES,
        default="present",
    )
    remarks = models.CharField(_("remarks"), max_length=200, blank=True)

    class Meta:
        ordering = ["-date"]
        verbose_name = _("teacher attendance")
        verbose_name_plural = _("teacher attendances")
        unique_together = ("teacher", "date")

    def __str__(self):
        return f"{self.teacher} - {self.date} - {self.status}"
