"""Decorators for role-based access control."""
from functools import wraps

from django.contrib.auth.decorators import user_passes_test
from django.core.exceptions import PermissionDenied


def role_required(*roles):
    """Decorator restricting a view to specific user roles."""
    def check(user):
        if not user.is_authenticated:
            return False
        return user.role in roles

    return user_passes_test(check, login_url="accounts:login")


def staff_required(view_func):
    """Decorator restricting a view to staff members."""
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_staff:
            raise PermissionDenied
        return view_func(request, *args, **kwargs)

    return _wrapped
