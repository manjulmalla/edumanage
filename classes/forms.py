"""Forms for the classes app."""
from django import forms

from .models import ClassRoom, Timetable


class ClassRoomForm(forms.ModelForm):
    """Create/update a classroom."""

    class Meta:
        model = ClassRoom
        fields = [
            "name", "department", "class_teacher", "room_number",
            "capacity", "academic_year", "section", "is_active",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = "form-select" if isinstance(field.widget, forms.Select) \
                else "form-control"
            field.widget.attrs.update({"class": css})


class TimetableForm(forms.ModelForm):
    """Create/update a timetable entry."""

    class Meta:
        model = Timetable
        fields = [
            "classroom", "teacher", "subject", "day",
            "start_time", "end_time",
        ]
        widgets = {
            "start_time": forms.TimeInput(attrs={"type": "time"}),
            "end_time": forms.TimeInput(attrs={"type": "time"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = "form-select" if isinstance(field.widget, forms.Select) \
                else "form-control"
            field.widget.attrs.update({"class": css})
