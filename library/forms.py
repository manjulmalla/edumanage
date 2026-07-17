"""Forms for the library app."""
from django import forms

from .models import Book, BookCategory, BookIssue


class BookForm(forms.ModelForm):
    """Create/update a book."""

    class Meta:
        model = Book
        fields = [
            "isbn", "title", "author", "category", "publisher", "edition",
            "total_copies", "available_copies", "shelf_location",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = "form-select" if isinstance(field.widget, forms.Select) \
                else "form-control"
            field.widget.attrs.update({"class": css})


class BookCategoryForm(forms.ModelForm):
    """Create/update a book category."""

    class Meta:
        model = BookCategory
        fields = ["name", "description"]
        widgets = {"description": forms.Textarea(attrs={"rows": 2})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = "form-select" if isinstance(field.widget, forms.Select) \
                else "form-control"
            field.widget.attrs.update({"class": css})


class BookIssueForm(forms.ModelForm):
    """Issue a book."""

    class Meta:
        model = BookIssue
        fields = ["book", "student", "teacher", "issue_date", "due_date"]
        widgets = {
            "issue_date": forms.DateInput(attrs={"type": "date"}),
            "due_date": forms.DateInput(attrs={"type": "date"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = "form-select" if isinstance(field.widget, forms.Select) \
                else "form-control"
            field.widget.attrs.update({"class": css})

    def clean(self):
        cleaned = super().clean()
        if not cleaned.get("student") and not cleaned.get("teacher"):
            raise forms.ValidationError(
                "Provide either a student or a teacher borrower."
            )
        return cleaned


class BookReturnForm(forms.ModelForm):
    """Return a book and record fine."""

    class Meta:
        model = BookIssue
        fields = ["return_date", "fine_amount"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            field.widget.attrs.update({"class": "form-control"})
