"""URL patterns for the fees app."""
from django.urls import path

from . import views

app_name = "fees"

urlpatterns = [
    path("", views.fee_dashboard, name="fee_dashboard"),
    path("structures/", views.fee_structure_list, name="fee_structure_list"),
    path(
        "structures/create/",
        views.fee_structure_create, name="fee_structure_create"
    ),
    path("invoices/", views.invoice_list, name="invoice_list"),
    path("invoices/create/", views.invoice_create, name="invoice_create"),
    path("payments/create/", views.payment_create, name="payment_create"),
    path("payments/history/", views.payment_history, name="payment_history"),
    path("pending/", views.pending_fees, name="pending_fees"),
]
