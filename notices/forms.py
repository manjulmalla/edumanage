"""Forms for the notices app."""
import os

from django import forms

from .models import Notice


class NoticeForm(forms.ModelForm):
    """Create/update a notice."""

    class Meta:
        model = Notice
        fields = [
            "title", "content", "audience", "attachment", "is_important",
        ]
        widgets = {"content": forms.Textarea(attrs={"rows": 4})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if name == "attachment":
                field.widget.attrs.update({"class": "form-control"})
            elif field.widget.__class__.__name__ == "CheckboxInput":
                continue
            else:
                css = "form-select" if isinstance(field.widget, forms.Select) \
                    else "form-control"
                field.widget.attrs.update({"class": css})

    def clean_attachment(self):
        attachment = self.cleaned_data.get("attachment")
        if attachment:
            allowed = [".pdf", ".doc", ".docx", ".png", ".jpg", ".jpeg", ".zip"]
            ext = os.path.splitext(attachment.name)[1].lower()
            if ext not in allowed:
                raise forms.ValidationError("Unsupported attachment type.")
            if attachment.size > 10 * 1024 * 1024:
                raise forms.ValidationError("Attachment too large (10 MB).")
        return attachment
