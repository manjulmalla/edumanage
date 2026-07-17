"""Views for the fees app."""
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q, Sum
from django.shortcuts import get_object_or_404, redirect, render

from .forms import FeeStructureForm, InvoiceForm, PaymentForm
from .models import FeeStructure, Invoice, Payment


@login_required
def fee_dashboard(request):
    """Fees overview: totals and pending."""
    total_collected = Payment.objects.aggregate(
        total=Sum("amount")
    )["total"] or 0
    total_invoiced = Invoice.objects.aggregate(
        total=Sum("amount")
    )["total"] or 0
    pending = Invoice.objects.filter(is_paid=False).count()
    invoices = Invoice.objects.select_related(
        "student__user"
    ).all()[:15]
    return render(
        request, "fees/fee_dashboard.html",
        {
            "total_collected": total_collected,
            "total_invoiced": total_invoiced,
            "pending": pending,
            "invoices": invoices,
        },
    )


@login_required
def fee_structure_list(request):
    """List fee structures."""
    structures = FeeStructure.objects.all()
    return render(
        request, "fees/fee_structure_list.html", {"structures": structures}
    )


@login_required
def fee_structure_create(request):
    """Create a fee structure."""
    if request.method == "POST":
        form = FeeStructureForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Fee structure added.")
            return redirect("fees:fee_structure_list")
    else:
        form = FeeStructureForm()
    return render(
        request, "fees/fee_structure_form.html", {"form": form}
    )


@login_required
def invoice_list(request):
    """List invoices."""
    invoices = Invoice.objects.select_related("student__user").all()
    return render(request, "fees/invoice_list.html", {"invoices": invoices})


@login_required
def invoice_create(request):
    """Create an invoice."""
    if request.method == "POST":
        form = InvoiceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Invoice generated.")
            return redirect("fees:invoice_list")
    else:
        form = InvoiceForm()
    return render(request, "fees/invoice_form.html", {"form": form})


@login_required
def payment_create(request):
    """Record a payment; mark invoice paid if balance clears."""
    if request.method == "POST":
        form = PaymentForm(request.POST)
        if form.is_valid():
            payment = form.save()
            invoice = payment.invoice
            if invoice.due_balance <= 0:
                invoice.is_paid = True
                invoice.save()
            messages.success(request, "Payment recorded.")
            return redirect("fees:invoice_list")
    else:
        form = PaymentForm()
    return render(request, "fees/payment_form.html", {"form": form})


@login_required
def payment_history(request):
    """Show payment history."""
    payments = Payment.objects.select_related(
        "invoice__student__user"
    ).all()
    return render(
        request, "fees/payment_history.html", {"payments": payments}
    )


@login_required
def pending_fees(request):
    """List pending (unpaid) invoices."""
    invoices = Invoice.objects.filter(is_paid=False).select_related(
        "student__user"
    )
    return render(
        request, "fees/pending_fees.html", {"invoices": invoices}
    )
