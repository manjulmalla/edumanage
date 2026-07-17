"""Views for the accounts app (auth & profile)."""
from django.contrib import messages
from django.contrib.auth import (
    login, logout, update_session_auth_hash,
)
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import (
    PasswordChangeForm, PasswordResetForm,
)
from django.contrib.auth.views import (
    LoginView, LogoutView, PasswordChangeDoneView,
    PasswordChangeView, PasswordResetCompleteView,
    PasswordResetConfirmView, PasswordResetDoneView,
    PasswordResetView,
)
from django.shortcuts import redirect, render
from django.urls import reverse_lazy

from .forms import ChangePasswordForm, UserProfileForm, UserRegisterForm


class CustomLoginView(LoginView):
    """Login view with bootstrap styling handled in template."""

    template_name = "accounts/login.html"
    redirect_authenticated_user = True


class CustomLogoutView(LogoutView):
    """Logout view."""

    next_page = reverse_lazy("login")


def register(request):
    """Public user registration."""
    if request.user.is_authenticated:
        return redirect("dashboard")
    if request.method == "POST":
        form = UserRegisterForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Account created successfully. Welcome!")
            return redirect("dashboard")
    else:
        form = UserRegisterForm()
    return render(request, "accounts/register.html", {"form": form})


@login_required
def profile(request):
    """Display the current user's profile."""
    return render(request, "accounts/profile.html", {"user_obj": request.user})


@login_required
def edit_profile(request):
    """Edit the current user's profile."""
    if request.method == "POST":
        form = UserProfileForm(
            request.POST, request.FILES, instance=request.user
        )
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully.")
            return redirect("profile")
    else:
        form = UserProfileForm(instance=request.user)
    return render(request, "accounts/edit_profile.html", {"form": form})


@login_required
def change_password(request):
    """Custom change-password view."""
    if request.method == "POST":
        form = ChangePasswordForm(request.POST)
        if form.is_valid():
            user = request.user
            if not user.check_password(form.cleaned_data["old_password"]):
                messages.error(request, "Old password is incorrect.")
            else:
                user.set_password(form.cleaned_data["new_password"])
                user.save()
                update_session_auth_hash(request, user)
                messages.success(request, "Password changed successfully.")
                return redirect("profile")
    else:
        form = ChangePasswordForm()
    return render(request, "accounts/change_password.html", {"form": form})


@login_required
def settings_view(request):
    """User settings page."""
    return render(request, "accounts/settings.html")
