"""Models for the courses app."""
from django.db import models
from django.utils.translation import gettext_lazy as _

from departments.models import Department
from students.models import Student
from teachers.models import Teacher


class Course(models.Model):
    """A course offered by a department, taught by a teacher."""

    code = models.CharField(_("course code"), max_length=20)
    title = models.CharField(_("title"), max_length=150)
    department = models.ForeignKey(
        Department, on_delete=models.SET_NULL, null=True,
        related_name="courses",
    )
    teacher = models.ForeignKey(
        Teacher, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="courses",
    )
    credit_hours = models.PositiveIntegerField(_("credit hours"), default=3)
    semester = models.CharField(_("semester"), max_length=20, blank=True)
    academic_year = models.CharField(_("academic year"), max_length=20, blank=True)
    description = models.TextField(_("description"), blank=True)
    is_active = models.BooleanField(_("active"), default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["code", "title"]
        verbose_name = _("course")
        verbose_name_plural = _("courses")
        unique_together = ("code", "academic_year")
        indexes = [models.Index(fields=["code"])]

    def __str__(self):
        return f"{self.code} - {self.title}"

    @property
    def student_count(self):
        return self.enrollments.count()


class Enrollment(models.Model):
    """A student's enrollment in a course."""

    student = models.ForeignKey(
        Student, on_delete=models.CASCADE, related_name="enrollments"
    )
    course = models.ForeignKey(
        Course, on_delete=models.CASCADE, related_name="enrollments"
    )
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("student", "course")
        ordering = ["-enrolled_at"]

    def __str__(self):
        return f"{self.student} -> {self.course}"
