"""URL configuration for EduManage."""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("", include("dashboard.urls")),
    path("students/", include("students.urls")),
    path("teachers/", include("teachers.urls")),
    path("departments/", include("departments.urls")),
    path("courses/", include("courses.urls")),
    path("classes/", include("classes.urls")),
    path("attendance/", include("attendance.urls")),
    path("examinations/", include("examinations.urls")),
    path("grades/", include("grades.urls")),
    path("assignments/", include("assignments.urls")),
    path("library/", include("library.urls")),
    path("fees/", include("fees.urls")),
    path("notices/", include("notices.urls")),
    path("reports/", include("reports.urls")),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL, document_root=settings.MEDIA_ROOT
    )
