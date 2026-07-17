"""URL patterns for the grades app."""
from django.urls import path

from . import views

app_name = "grades"

urlpatterns = [
    path("", views.grade_list, name="grade_list"),
    path("create/", views.grade_create, name="grade_create"),
    path("publish/", views.publish_grades, name="publish_grades"),
    path("<int:pk>/update/", views.grade_update, name="grade_update"),
    path("<int:pk>/delete/", views.grade_delete, name="grade_delete"),
    path("result-card/<int:pk>/", views.result_card, name="result_card"),
    path("transcript/<int:pk>/", views.transcript, name="transcript"),
]
