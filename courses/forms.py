"""Forms for the courses app."""
from django import forms

from .models import Course


class CourseForm(forms.ModelForm):
    """Create/update a course."""

    class Meta:
        model = Course
        fields = [
            "code", "title", "department", "teacher", "credit_hours",
            "semester", "academic_year", "description", "is_active",
        ]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = "form-select" if isinstance(field.widget, forms.Select) \
                else "form-control"
            field.widget.attrs.update({"class": css})
