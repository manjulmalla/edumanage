"""Models for the grades app."""
from django.db import models
from django.utils.translation import gettext_lazy as _

from courses.models import Course
from examinations.models import Examination
from students.models import Student


def grade_from_percentage(pct):
    """Return letter grade and grade point from percentage."""
    if pct >= 90:
        return "A+", 4.0
    if pct >= 80:
        return "A", 3.6
    if pct >= 70:
        return "B+", 3.2
    if pct >= 60:
        return "B", 2.8
    if pct >= 50:
        return "C+", 2.4
    if pct >= 40:
        return "C", 2.0
    return "F", 0.0


class Grade(models.Model):
    """Aggregated grade for a student in a course for a given exam."""

    student = models.ForeignKey(
        Student, on_delete=models.CASCADE, related_name="grades"
    )
    course = models.ForeignKey(
        Course, on_delete=models.CASCADE, related_name="grades"
    )
    exam = models.ForeignKey(
        Examination, on_delete=models.SET_NULL, null=True,
        related_name="grades",
    )
    marks_obtained = models.DecimalField(
        _("marks obtained"), max_digits=6, decimal_places=2, default=0
    )
    total_marks = models.DecimalField(
        _("total marks"), max_digits=6, decimal_places=2, default=100
    )
    grade_letter = models.CharField(_("grade"), max_length=3, blank=True)
    grade_point = models.DecimalField(
        _("grade point"), max_digits=3, decimal_places=2, default=0
    )
    gpa = models.DecimalField(
        _("GPA"), max_digits=3, decimal_places=2, default=0
    )
    is_published = models.BooleanField(_("published"), default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = _("grade")
        verbose_name_plural = _("grades")
        unique_together = ("student", "course", "exam")

    def __str__(self):
        return f"{self.student} | {self.course} | {self.grade_letter}"

    def save(self, *args, **kwargs):
        if self.total_marks:
            pct = (float(self.marks_obtained) / float(self.total_marks)) * 100
            self.grade_letter, self.grade_point = grade_from_percentage(pct)
            self.gpa = round(self.grade_point, 2)
        super().save(*args, **kwargs)

    @classmethod
    def calculate_cgpa(cls, student):
        """Compute cumulative GPA across all published grades."""
        grades = cls.objects.filter(
            student=student, is_published=True
        ).select_related("course")
        if not grades:
            return 0.0
        total_points = sum(float(g.gpa) for g in grades)
        return round(total_points / len(grades), 2)
