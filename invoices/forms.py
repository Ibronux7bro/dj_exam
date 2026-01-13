from django import forms
from .models import Invoice, InvoiceProduct


class InvoiceForm(forms.ModelForm):
    class Meta:
        model = Invoice
        fields = ['customer', 'status']


class InvoiceProductForm(forms.ModelForm):
    class Meta:
        model = InvoiceProduct
        fields = ['product', 'quantity']

InvoiceProductFormSet = forms.inlineformset_factory(
    Invoice, InvoiceProduct,
    form=InvoiceProductForm,
    fields=['product', 'quantity'],
    extra=1,
    can_delete=True
)
