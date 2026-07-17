"""URL patterns for the classes app."""
from django.urls import path

from . import views

app_name = "classes"

urlpatterns = [
    path("", views.classroom_list, name="classroom_list"),
    path("create/", views.classroom_create, name="classroom_create"),
    path(
        "<int:pk>/", views.classroom_detail, name="classroom_detail"
    ),
    path(
        "<int:pk>/update/", views.classroom_update, name="classroom_update"
    ),
    path(
        "<int:pk>/delete/", views.classroom_delete, name="classroom_delete"
    ),
    path(
        "<int:pk>/timetable/add/",
        views.timetable_create, name="timetable_create"
    ),
    path(
        "timetable/<int:pk>/delete/",
        views.timetable_delete, name="timetable_delete"
    ),
]
