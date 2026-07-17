"""Forms for the examinations app."""
from django import forms

from .models import Examination, ExamResult, ExamSchedule


class ExaminationForm(forms.ModelForm):
    """Create/update an examination."""

    class Meta:
        model = Examination
        fields = [
            "title", "exam_type", "course", "date", "start_time", "end_time",
            "total_marks", "hall", "description",
        ]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
            "start_time": forms.TimeInput(attrs={"type": "time"}),
            "end_time": forms.TimeInput(attrs={"type": "time"}),
            "description": forms.Textarea(attrs={"rows": 2}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = "form-select" if isinstance(field.widget, forms.Select) \
                else "form-control"
            field.widget.attrs.update({"class": css})


class ExamScheduleForm(forms.ModelForm):
    """Create/update an exam schedule."""

    class Meta:
        model = ExamSchedule
        fields = ["examination", "course", "date", "hall"]
        widgets = {"date": forms.DateInput(attrs={"type": "date"})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = "form-select" if isinstance(field.widget, forms.Select) \
                else "form-control"
            field.widget.attrs.update({"class": css})


class ExamResultForm(forms.ModelForm):
    """Enter a student's exam result."""

    class Meta:
        model = ExamResult
        fields = ["examination", "student", "obtained_marks", "remarks"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = "form-select" if isinstance(field.widget, forms.Select) \
                else "form-control"
            field.widget.attrs.update({"class": css})
