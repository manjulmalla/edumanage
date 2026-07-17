"""Forms for the assignments app."""
from django import forms

from .models import Assignment, Submission


class AssignmentForm(forms.ModelForm):
    """Create/update an assignment."""

    class Meta:
        model = Assignment
        fields = [
            "title", "course", "teacher", "description",
            "deadline", "max_marks",
        ]
        widgets = {
            "deadline": forms.DateTimeInput(attrs={"type": "datetime-local"}),
            "description": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = "form-select" if isinstance(field.widget, forms.Select) \
                else "form-control"
            field.widget.attrs.update({"class": css})


class SubmissionForm(forms.ModelForm):
    """Student submits an assignment (file upload)."""

    class Meta:
        model = Submission
        fields = ["file"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["file"].widget.attrs.update({"class": "form-control"})

    def clean_file(self):
        file = self.cleaned_data.get("file")
        if file:
            allowed = [".pdf", ".doc", ".docx", ".zip", ".png", ".jpg", ".jpeg"]
            ext = os.path.splitext(file.name)[1].lower()
            if ext not in allowed:
                raise forms.ValidationError(
                    "Unsupported file type. Allowed: PDF, DOC, ZIP, images."
                )
            if file.size > 10 * 1024 * 1024:
                raise forms.ValidationError("File too large (max 10 MB).")
        return file


class GradeSubmissionForm(forms.ModelForm):
    """Teacher feedback & marks for a submission."""

    class Meta:
        model = Submission
        fields = ["marks", "feedback"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            field.widget.attrs.update({"class": "form-control"})

    def save(self, commit=True):
        instance = super().save(commit=False)
        if instance.marks is not None:
            instance.is_graded = True
        if commit:
            instance.save()
        return instance
