"""Admin registration for the library app."""
from django.contrib import admin

from .models import Book, BookCategory, BookIssue


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    """Admin config for Book."""

    list_display = (
        "title", "author", "isbn", "category",
        "available_copies", "total_copies",
    )
    list_filter = ("category",)
    search_fields = ("title", "author", "isbn")


@admin.register(BookCategory)
class BookCategoryAdmin(admin.ModelAdmin):
    """Admin config for BookCategory."""

    list_display = ("name",)


@admin.register(BookIssue)
class BookIssueAdmin(admin.ModelAdmin):
    """Admin config for BookIssue."""

    list_display = ("book", "student", "teacher", "issue_date", "is_returned")
    list_filter = ("is_returned",)
