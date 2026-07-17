"""Forms for the students app."""
from django import forms

from .models import Student


class StudentForm(forms.ModelForm):
    """Create/update a student profile."""

    class Meta:
        model = Student
        fields = [
            "user", "student_id", "admission_number", "roll_number", "department",
            "classroom", "date_of_birth", "gender", "blood_group", "address",
            "guardian_name", "guardian_relation", "guardian_phone",
            "guardian_email", "emergency_contact", "academic_history",
            "admission_date", "is_active",
        ]
        widgets = {
            "date_of_birth": forms.DateInput(attrs={"type": "date"}),
            "admission_date": forms.DateInput(attrs={"type": "date"}),
            "address": forms.Textarea(attrs={"rows": 2}),
            "academic_history": forms.Textarea(attrs={"rows": 2}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = "form-select" if isinstance(field.widget, forms.Select) \
                else "form-control"
            field.widget.attrs.update({"class": css})
