"""URL patterns for the examinations app."""
from django.urls import path

from . import views

app_name = "examinations"

urlpatterns = [
    path("", views.examination_list, name="examination_list"),
    path("create/", views.examination_create, name="examination_create"),
    path(
        "result/create/", views.exam_result_create, name="exam_result_create"
    ),
    path("<int:pk>/", views.examination_detail, name="examination_detail"),
    path(
        "<int:pk>/update/", views.examination_update, name="examination_update"
    ),
    path(
        "<int:pk>/delete/", views.examination_delete, name="examination_delete"
    ),
    path(
        "<int:pk>/schedule/add/",
        views.exam_schedule_create, name="exam_schedule_create"
    ),
]
