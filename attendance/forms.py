"""Forms for the attendance app."""
from django import forms

from .models import Attendance, TeacherAttendance


class AttendanceForm(forms.ModelForm):
    """Single attendance entry."""

    class Meta:
        model = Attendance
        fields = ["student", "course", "teacher", "date", "status", "remarks"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = "form-select" if isinstance(field.widget, forms.Select) \
                else "form-control"
            field.widget.attrs.update({"class": css})


class BulkAttendanceForm(forms.Form):
    """Bulk attendance for a course on a date."""

    course = forms.ModelChoiceField(
        queryset=__import__(
            "courses.models", fromlist=["Course"]
        ).Course.objects.all(),
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    date = forms.DateField(
        widget=forms.DateInput(attrs={"type": "date", "class": "form-control"})
    )


class TeacherAttendanceForm(forms.ModelForm):
    """Teacher attendance entry."""

    class Meta:
        model = TeacherAttendance
        fields = ["teacher", "date", "status", "remarks"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = "form-select" if isinstance(field.widget, forms.Select) \
                else "form-control"
            field.widget.attrs.update({"class": css})
