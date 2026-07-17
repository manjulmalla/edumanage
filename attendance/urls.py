"""URL patterns for the attendance app."""
from django.urls import path

from . import views

app_name = "attendance"

urlpatterns = [
    path("", views.attendance_list, name="attendance_list"),
    path("create/", views.attendance_create, name="attendance_create"),
    path("bulk/", views.attendance_bulk, name="attendance_bulk"),
    path("report/", views.attendance_report, name="attendance_report"),
    path("<int:pk>/update/", views.attendance_update, name="attendance_update"),
    path(
        "<int:pk>/delete/", views.attendance_delete, name="attendance_delete"
    ),
    path(
        "teacher/", views.teacher_attendance, name="teacher_attendance"
    ),
    path(
        "teacher/create/",
        views.teacher_attendance_create, name="teacher_attendance_create"
    ),
]
