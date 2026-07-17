"""Forms for the fees app."""
from django import forms

from .models import FeeStructure, Invoice, Payment


class FeeStructureForm(forms.ModelForm):
    """Create/update a fee structure."""

    class Meta:
        model = FeeStructure
        fields = ["name", "description", "amount", "academic_year", "is_active"]
        widgets = {"description": forms.Textarea(attrs={"rows": 2})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = "form-select" if isinstance(field.widget, forms.Select) \
                else "form-control"
            field.widget.attrs.update({"class": css})


class InvoiceForm(forms.ModelForm):
    """Generate an invoice for a student."""

    class Meta:
        model = Invoice
        fields = [
            "student", "fee_structure", "title", "amount", "due_date",
        ]
        widgets = {"due_date": forms.DateInput(attrs={"type": "date"})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = "form-select" if isinstance(field.widget, forms.Select) \
                else "form-control"
            field.widget.attrs.update({"class": css})


class PaymentForm(forms.ModelForm):
    """Record a payment against an invoice."""

    class Meta:
        model = Payment
        fields = ["invoice", "amount", "method", "reference", "received_by"]
        widgets = {"paid_on": forms.DateInput(attrs={"type": "date"})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = "form-select" if isinstance(field.widget, forms.Select) \
                else "form-control"
            field.widget.attrs.update({"class": css})
