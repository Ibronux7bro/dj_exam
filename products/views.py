from django.shortcuts import render
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from services.permission_service import can_change_invoice_status
from invoices.models import Invoice, InvoiceProduct
from customers.models import Customer
from products.models import Product
from services.permission_service import has_permission

# Create your views here.
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_invoice(request):

    user = request.user

    if not has_permission(user, 'Invoices', 'create'):
        return Response({'error': 'Permission denied'}, status=403)

    data = request.data

    try:
        customer = Customer.objects.get(id=data.get('customer_id'))
    except Customer.DoesNotExist:
        return Response({'error': 'Invalid customer'}, status=400)

    invoice = Invoice.objects.create(
        customer=customer,
        total_amount=0,
        status='pending',
        created_by=user
    )

    total = 0

    for item in data.get('items', []):
        product = Product.objects.get(id=item['product_id'])
        quantity = item['quantity']
        amount = product.price * quantity

        InvoiceProduct.objects.create(
            invoice=invoice,
            product=product,
            quantity=quantity,
            amount=amount,
            created_by=user
        )

        total += amount

    invoice.total_amount = total
    invoice.save()

    return Response(
        {'message': 'Invoice created', 'invoice_id': invoice.id},
        status=201
    )

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def change_invoice_status(request, invoice_id):

    user = request.user

    if not can_change_invoice_status(user):
        return Response({'error': 'Only sales manager allowed'}, status=403)

    try:
        invoice = Invoice.objects.get(id=invoice_id)
    except Invoice.DoesNotExist:
        return Response({'error': 'Invoice not found'}, status=404)

    new_status = request.data.get('status')

    if new_status not in ['paid', 'refused']:
        return Response({'error': 'Invalid status'}, status=400)

    invoice.status = new_status
    invoice.updated_by = user
    invoice.save()

    return Response({'message': 'Invoice status updated'})


# ================= TEMPLATE VIEWS (CBV) =================
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .forms import ProductForm

class ProductListView(ListView):
    model = Product
    template_name = 'products/product_list.html'
    context_object_name = 'products'

class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'products/product_form.html'
    success_url = reverse_lazy('product_list')

class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'products/product_form.html'
    success_url = reverse_lazy('product_list')

class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'products/product_confirm_delete.html'
    success_url = reverse_lazy('product_list')

