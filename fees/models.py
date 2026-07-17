"""Models for the fees app."""
from django.db import models
from django.utils.translation import gettext_lazy as _

from students.models import Student


class FeeStructure(models.Model):
    """Defines a fee type and its amount for a category."""

    name = models.CharField(_("name"), max_length=100)
    description = models.TextField(_("description"), blank=True)
    amount = models.DecimalField(
        _("amount"), max_digits=12, decimal_places=2
    )
    academic_year = models.CharField(_("academic year"), max_length=20)
    is_active = models.BooleanField(_("active"), default=True)

    class Meta:
        verbose_name = _("fee structure")
        verbose_name_plural = _("fee structures")
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} - {self.amount}"


class Invoice(models.Model):
    """A fee invoice generated for a student."""

    student = models.ForeignKey(
        Student, on_delete=models.CASCADE, related_name="invoices"
    )
    fee_structure = models.ForeignKey(
        FeeStructure, on_delete=models.SET_NULL, null=True,
        related_name="invoices",
    )
    title = models.CharField(_("title"), max_length=150)
    amount = models.DecimalField(
        _("amount"), max_digits=12, decimal_places=2
    )
    issued_date = models.DateField(_("issued date"), auto_now_add=True)
    due_date = models.DateField(_("due date"))
    is_paid = models.BooleanField(_("paid"), default=False)

    class Meta:
        verbose_name = _("invoice")
        verbose_name_plural = _("invoices")
        ordering = ["-issued_date"]

    def __str__(self):
        return f"Invoice {self.id} - {self.student}"

    @property
    def paid_amount(self):
        return sum((p.amount for p in self.payments.all()), 0)

    @property
    def due_balance(self):
        return self.amount - self.paid_amount


class Payment(models.Model):
    """A payment recorded against an invoice."""

    PAYMENT_METHODS = [
        ("cash", _("Cash")),
        ("bank", _("Bank Transfer")),
        ("card", _("Card")),
        ("online", _("Online")),
    ]

    invoice = models.ForeignKey(
        Invoice, on_delete=models.CASCADE, related_name="payments"
    )
    amount = models.DecimalField(
        _("amount"), max_digits=12, decimal_places=2
    )
    method = models.CharField(
        _("method"), max_length=10, choices=PAYMENT_METHODS, default="cash"
    )
    paid_on = models.DateField(_("paid on"), auto_now_add=True)
    reference = models.CharField(_("reference"), max_length=100, blank=True)
    received_by = models.CharField(_("received by"), max_length=100, blank=True)

    class Meta:
        verbose_name = _("payment")
        verbose_name_plural = _("payments")
        ordering = ["-paid_on"]

    def __str__(self):
        return f"Payment {self.amount} for {self.invoice}"
