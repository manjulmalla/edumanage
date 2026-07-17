"""URL patterns for the reports app."""
from django.urls import path

from . import views

app_name = "reports"

urlpatterns = [
    path("", views.report_index, name="report_index"),
    path("student/pdf/", views.student_report_pdf, name="student_pdf"),
    path("teacher/pdf/", views.teacher_report_pdf, name="teacher_pdf"),
    path(
        "attendance/pdf/", views.attendance_report_pdf, name="attendance_pdf"
    ),
    path(
        "result/<int:pk>/pdf/", views.result_report_pdf, name="result_pdf"
    ),
    path("fee/pdf/", views.fee_report_pdf, name="fee_pdf"),
    path("library/pdf/", views.library_report_pdf, name="library_pdf"),
]
