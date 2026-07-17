"""URL patterns for the dashboard app."""
from django.contrib.auth.decorators import login_required
from django.urls import path

from . import views

app_name = "dashboard"

urlpatterns = [
    path("", views.home, name="home"),
    path("dashboard/", login_required(views.dashboard), name="dashboard"),
]
