"""Models for the assignments app."""
import os

from django.db import models
from django.utils.translation import gettext_lazy as _

from courses.models import Course
from students.models import Student
from teachers.models import Teacher


def assignment_upload_path(instance, filename):
    """Generate a secure upload path for assignment files."""
    ext = os.path.splitext(filename)[1].lower()
    return f"assignments/{instance.assignment.id}/{instance.id}{ext}"


def submission_upload_path(instance, filename):
    """Generate a secure upload path for submission files."""
    ext = os.path.splitext(filename)[1].lower()
    return f"submissions/{instance.assignment.id}/{instance.id}{ext}"


class Assignment(models.Model):
    """An assignment created by a teacher for a course."""

    title = models.CharField(_("title"), max_length=200)
    course = models.ForeignKey(
        Course, on_delete=models.CASCADE, related_name="assignments"
    )
    teacher = models.ForeignKey(
        Teacher, on_delete=models.SET_NULL, null=True,
        related_name="assignments",
    )
    description = models.TextField(_("description"), blank=True)
    deadline = models.DateTimeField(_("deadline"))
    max_marks = models.PositiveIntegerField(_("max marks"), default=100)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-deadline"]
        verbose_name = _("assignment")
        verbose_name_plural = _("assignments")

    def __str__(self):
        return self.title

    @property
    def is_pending(self):
        from django.utils import timezone

        return self.deadline >= timezone.now()


class Submission(models.Model):
    """A student's submission for an assignment."""

    assignment = models.ForeignKey(
        Assignment, on_delete=models.CASCADE, related_name="submissions"
    )
    student = models.ForeignKey(
        Student, on_delete=models.CASCADE, related_name="submissions"
    )
    file = models.FileField(
        _("file"), upload_to=submission_upload_path, blank=True, null=True
    )
    submitted_at = models.DateTimeField(auto_now_add=True)
    marks = models.DecimalField(
        _("marks"), max_digits=6, decimal_places=2, null=True, blank=True
    )
    feedback = models.TextField(_("feedback"), blank=True)
    is_graded = models.BooleanField(_("graded"), default=False)

    class Meta:
        ordering = ["-submitted_at"]
        verbose_name = _("submission")
        verbose_name_plural = _("submissions")
        unique_together = ("assignment", "student")

    def __str__(self):
        return f"{self.student} -> {self.assignment}"
