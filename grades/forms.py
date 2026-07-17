"""Forms for the grades app."""
from django import forms

from .models import Grade


class GradeForm(forms.ModelForm):
    """Enter/ edit a grade."""

    class Meta:
        model = Grade
        fields = [
            "student", "course", "exam", "marks_obtained",
            "total_marks", "is_published",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = "form-select" if isinstance(field.widget, forms.Select) \
                else "form-control"
            field.widget.attrs.update({"class": css})


class PublishGradesForm(forms.Form):
    """Select a course to publish grades."""

    course = forms.ModelChoiceField(
        queryset=__import__(
            "courses.models", fromlist=["Course"]
        ).Course.objects.all(),
        widget=forms.Select(attrs={"class": "form-select"}),
    )
