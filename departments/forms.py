"""Forms for the departments app."""
from django import forms

from .models import Department


class DepartmentForm(forms.ModelForm):
    """Create/update a department."""

    class Meta:
        model = Department
        fields = ["code", "name", "description", "established_date", "is_active"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
            "established_date": forms.DateInput(attrs={"type": "date"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = "form-select" if isinstance(field.widget, forms.Select) \
                else "form-control"
            field.widget.attrs.update({"class": css})
