"""Models for the library app."""
from datetime import timedelta

from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

from students.models import Student
from teachers.models import Teacher


class BookCategory(models.Model):
    """Category for books."""

    name = models.CharField(_("name"), max_length=100, unique=True)
    description = models.TextField(_("description"), blank=True)

    class Meta:
        verbose_name = _("book category")
        verbose_name_plural = _("book categories")
        ordering = ["name"]

    def __str__(self):
        return self.name


class Book(models.Model):
    """A book in the library."""

    isbn = models.CharField(_("ISBN"), max_length=20, unique=True)
    title = models.CharField(_("title"), max_length=200)
    author = models.CharField(_("author"), max_length=150)
    category = models.ForeignKey(
        BookCategory, on_delete=models.SET_NULL, null=True,
        related_name="books",
    )
    publisher = models.CharField(_("publisher"), max_length=150, blank=True)
    edition = models.CharField(_("edition"), max_length=50, blank=True)
    total_copies = models.PositiveIntegerField(_("total copies"), default=1)
    available_copies = models.PositiveIntegerField(
        _("available copies"), default=1
    )
    shelf_location = models.CharField(
        _("shelf location"), max_length=50, blank=True
    )
    added_on = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["title"]
        verbose_name = _("book")
        verbose_name_plural = _("books")
        indexes = [models.Index(fields=["isbn"])]

    def __str__(self):
        return f"{self.title} by {self.author}"

    @property
    def is_available(self):
        return self.available_copies > 0


class BookIssue(models.Model):
    """Issue/return record of a book to a borrower."""

    book = models.ForeignKey(
        Book, on_delete=models.CASCADE, related_name="issues"
    )
    student = models.ForeignKey(
        Student, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="book_issues",
    )
    teacher = models.ForeignKey(
        Teacher, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="book_issues",
    )
    issue_date = models.DateField(_("issue date"), default=timezone.now)
    due_date = models.DateField(_("due date"))
    return_date = models.DateField(
        _("return date"), null=True, blank=True
    )
    fine_amount = models.DecimalField(
        _("fine"), max_digits=8, decimal_places=2, default=0
    )
    is_returned = models.BooleanField(_("returned"), default=False)

    class Meta:
        ordering = ["-issue_date"]
        verbose_name = _("book issue")
        verbose_name_plural = _("book issues")

    def __str__(self):
        borrower = self.student or self.teacher
        return f"{self.book} -> {borrower}"

    def save(self, *args, **kwargs):
        if not self.due_date:
            self.due_date = self.issue_date + timedelta(days=14)
        super().save(*args, **kwargs)

    @property
    def is_overdue(self):
        if self.is_returned:
            return False
        return self.due_date < timezone.now().date()

    def calculate_fine(self, per_day=5):
        """Compute overdue fine (per day)."""
        if not self.is_overdue:
            return 0
        days = (timezone.now().date() - self.due_date).days
        return max(days, 0) * per_day
