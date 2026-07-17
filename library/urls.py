"""URL patterns for the library app."""
from django.urls import path

from . import views

app_name = "library"

urlpatterns = [
    path("", views.book_list, name="book_list"),
    path("create/", views.book_create, name="book_create"),
    path("<int:pk>/", views.book_detail, name="book_detail"),
    path("<int:pk>/update/", views.book_update, name="book_update"),
    path("<int:pk>/delete/", views.book_delete, name="book_delete"),
    path("issue/", views.issue_book, name="issue_book"),
    path("return/<int:pk>/", views.return_book, name="return_book"),
    path("categories/", views.category_list, name="category_list"),
    path("categories/create/", views.category_create, name="category_create"),
]
