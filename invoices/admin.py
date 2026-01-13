
from django.contrib import admin
from .models import Invoice, InvoiceProduct

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'invoice_date', 'total_amount', 'status')
    list_filter = ('status', 'invoice_date')
    search_fields = ('customer__name', 'id')
    inlines = []

class InvoiceProductInline(admin.TabularInline):
    model = InvoiceProduct
    extra = 1

# Re-register Invoice with the new Admin class
admin.site.unregister(Invoice)
admin.site.register(Invoice, InvoiceAdmin)
InvoiceAdmin.inlines = [InvoiceProductInline]
