"""Custom template tags for EduManage."""
from django import template

register = template.Library()


@register.filter
def subtract(value, arg):
    """Subtract arg from value."""
    try:
        return value - arg
    except TypeError:
        return value


@register.filter
def percentage(part, total):
    """Return percentage of part over total."""
    try:
        return round((part / total) * 100, 1)
    except (TypeError, ZeroDivisionError):
        return 0


@register.filter
def get_item(dictionary, key):
    """Return dictionary item by key."""
    if hasattr(dictionary, "get"):
        return dictionary.get(key)
    return None


@register.simple_tag
def active_nav(request, pattern):
    """Return 'active' if the current path starts with pattern."""
    try:
        path = request.path
    except AttributeError:
        return ""
    return "active" if path.startswith(pattern) else ""
