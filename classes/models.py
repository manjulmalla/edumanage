"""Models for the classes app."""
from django.db import models
from django.utils.translation import gettext_lazy as _

from departments.models import Department
from teachers.models import Teacher


class ClassRoom(models.Model):
    """A class/section that groups students and teachers."""

    name = models.CharField(_("name"), max_length=50)
    department = models.ForeignKey(
        Department, on_delete=models.SET_NULL, null=True,
        related_name="classrooms",
    )
    class_teacher = models.ForeignKey(
        Teacher, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="homerooms",
    )
    room_number = models.CharField(_("room number"), max_length=20, blank=True)
    capacity = models.PositiveIntegerField(_("capacity"), default=40)
    academic_year = models.CharField(_("academic year"), max_length=20, blank=True)
    section = models.CharField(_("section"), max_length=10, blank=True)
    is_active = models.BooleanField(_("active"), default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name", "section"]
        verbose_name = _("class room")
        verbose_name_plural = _("class rooms")
        unique_together = ("name", "section", "academic_year")

    def __str__(self):
        return f"{self.name} - {self.section}" if self.section else self.name

    @property
    def student_count(self):
        return self.students.count()


class Timetable(models.Model):
    """Timetable entry for a classroom."""

    WEEKDAYS = [
        (0, _("Monday")), (1, _("Tuesday")), (2, _("Wednesday")),
        (3, _("Thursday")), (4, _("Friday")), (5, _("Saturday")),
        (6, _("Sunday")),
    ]

    classroom = models.ForeignKey(
        ClassRoom, on_delete=models.CASCADE, related_name="timetable"
    )
    teacher = models.ForeignKey(
        Teacher, on_delete=models.SET_NULL, null=True, related_name="timetables"
    )
    subject = models.CharField(_("subject"), max_length=100)
    day = models.PositiveSmallIntegerField(_("day"), choices=WEEKDAYS)
    start_time = models.TimeField(_("start time"))
    end_time = models.TimeField(_("end time"))

    class Meta:
        ordering = ["day", "start_time"]
        verbose_name = _("timetable entry")
        verbose_name_plural = _("timetable entries")

    def __str__(self):
        return f"{self.classroom} | {self.subject} | {self.get_day_display()}"
