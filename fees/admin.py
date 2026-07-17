"""Admin registration for the fees app."""
from django.contrib import admin

from .models import FeeStructure, Invoice, Payment


@admin.register(FeeStructure)
class FeeStructureAdmin(admin.ModelAdmin):
    """Admin config for FeeStructure."""

    list_display = ("name", "amount", "academic_year", "is_active")


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    """Admin config for Invoice."""

    list_display = ("id", "student", "title", "amount", "due_date", "is_paid")
    list_filter = ("is_paid",)
    search_fields = ("student__user__first_name", "title")


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    """Admin config for Payment."""

    list_display = ("invoice", "amount", "method", "paid_on")
    list_filter = ("method",)
