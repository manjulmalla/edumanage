"""Forms for the accounts app."""
from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import (
    AuthenticationForm,
    UserCreationForm,
)
from django.forms import ModelForm

User = get_user_model()


class UserRegisterForm(UserCreationForm):
    """Registration form for new users."""

    class Meta:
        model = User
        fields = [
            "first_name", "last_name", "email", "phone",
            "address", "role", "photo",
        ]
        widgets = {
            "address": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({"class": "form-control"})
        self.fields["role"].widget.attrs.update({"class": "form-select"})


class UserLoginForm(AuthenticationForm):
    """Login form using the email field."""

    username = forms.EmailField(
        widget=forms.EmailInput(attrs={"class": "form-control"})
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["password"].widget.attrs.update({"class": "form-control"})


class UserProfileForm(ModelForm):
    """Profile editing form (excludes sensitive fields)."""

    class Meta:
        model = User
        fields = ["first_name", "last_name", "phone", "address", "photo"]
        widgets = {
            "address": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            if field != "photo":
                self.fields[field].widget.attrs.update({"class": "form-control"})


class ChangePasswordForm(forms.Form):
    """Simple change-password form validated against the user."""

    old_password = forms.CharField(
        widget=forms.PasswordInput(attrs={"class": "form-control"})
    )
    new_password = forms.CharField(
        widget=forms.PasswordInput(attrs={"class": "form-control"})
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={"class": "form-control"})
    )

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("new_password") != cleaned.get("confirm_password"):
            raise forms.ValidationError("New passwords do not match.")
        return cleaned
