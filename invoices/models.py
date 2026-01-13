from django.db import models
from common.models import BaseModel

class Invoice(BaseModel):
    STATUS = (
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('refused', 'Refused'),
    )

    customer = models.ForeignKey(
        'customers.Customer',
        on_delete=models.PROTECT,
        related_name='invoices'
    )

    invoice_date = models.DateField(auto_now_add=True)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(
        max_length=10,
        choices=STATUS,
        default='pending'
    )

    def __str__(self):
        return f"Invoice #{self.id}"


class InvoiceProduct(BaseModel):
    invoice = models.ForeignKey(
        Invoice,
        on_delete=models.CASCADE,
        related_name='items'
    )

    product = models.ForeignKey(
        'products.Product',
        on_delete=models.PROTECT
    )

    quantity = models.IntegerField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
