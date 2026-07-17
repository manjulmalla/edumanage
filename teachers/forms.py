"""Forms for the teachers app."""
from django import forms

from .models import Teacher


class TeacherForm(forms.ModelForm):
    """Create/update a teacher profile."""

    class Meta:
        model = Teacher
        fields = [
            "user", "teacher_id", "department", "qualification", "experience_years",
            "joining_date", "salary", "gender", "date_of_birth",
            "emergency_contact", "is_active",
        ]
        widgets = {
            "joining_date": forms.DateInput(attrs={"type": "date"}),
            "date_of_birth": forms.DateInput(attrs={"type": "date"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = "form-select" if isinstance(field.widget, forms.Select) \
                else "form-control"
            field.widget.attrs.update({"class": css})
