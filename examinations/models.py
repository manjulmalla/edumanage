"""Models for the examinations app."""
from django.db import models
from django.utils.translation import gettext_lazy as _

from courses.models import Course
from students.models import Student


class Examination(models.Model):
    """An exam for a course."""

    EXAM_TYPES = [
        ("mid_term", _("Mid Term")),
        ("final", _("Final")),
        ("practical", _("Practical")),
        ("viva", _("Viva")),
        ("quiz", _("Quiz")),
    ]

    title = models.CharField(_("title"), max_length=150)
    exam_type = models.CharField(
        _("exam type"), max_length=15, choices=EXAM_TYPES, default="mid_term"
    )
    course = models.ForeignKey(
        Course, on_delete=models.CASCADE, related_name="examinations"
    )
    date = models.DateField(_("date"))
    start_time = models.TimeField(_("start time"), null=True, blank=True)
    end_time = models.TimeField(_("end time"), null=True, blank=True)
    total_marks = models.PositiveIntegerField(_("total marks"), default=100)
    hall = models.CharField(_("hall"), max_length=50, blank=True)
    description = models.TextField(_("description"), blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["date", "title"]
        verbose_name = _("examination")
        verbose_name_plural = _("examinations")

    def __str__(self):
        return f"{self.title} ({self.get_exam_type_display()})"


class ExamSchedule(models.Model):
    """Schedule entry linking exam, course, date & hall."""

    examination = models.ForeignKey(
        Examination, on_delete=models.CASCADE, related_name="schedules"
    )
    course = models.ForeignKey(
        Course, on_delete=models.CASCADE, related_name="exam_schedules"
    )
    date = models.DateField(_("date"))
    hall = models.CharField(_("hall"), max_length=50, blank=True)

    class Meta:
        verbose_name = _("exam schedule")
        verbose_name_plural = _("exam schedules")

    def __str__(self):
        return f"{self.course} - {self.date} - {self.hall}"


class ExamResult(models.Model):
    """Result of a student for an examination (used by grades app)."""

    examination = models.ForeignKey(
        Examination, on_delete=models.CASCADE, related_name="results"
    )
    student = models.ForeignKey(
        Student, on_delete=models.CASCADE, related_name="exam_results"
    )
    obtained_marks = models.DecimalField(
        _("obtained marks"), max_digits=6, decimal_places=2, default=0
    )
    remarks = models.CharField(_("remarks"), max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("exam result")
        verbose_name_plural = _("exam results")
        unique_together = ("examination", "student")

    def __str__(self):
        return f"{self.student} - {self.examination}: {self.obtained_marks}"
