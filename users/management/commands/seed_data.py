from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from roles.models import Role
from products.models import Product
from customers.models import Customer
from invoices.models import Invoice, InvoiceProduct
import random
from decimal import Decimal

User = get_user_model()

class Command(BaseCommand):
    help = 'Seeds database with initial data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')

        # 1. Roles
        roles = ['Admin', 'Sales Manager', 'Sales Person']
        role_objs = {}
        for role_name in roles:
            role, created = Role.objects.get_or_create(name=role_name)
            role_objs[role_name] = role
            if created:
                self.stdout.write(f'Created role: {role_name}')

        # 2. Superuser
        if not User.objects.filter(email='admin@example.com').exists():
            admin_user = User.objects.create_superuser(
                email='admin@example.com',
                password='admin',
                name='Super Admin',
                role=role_objs['Admin']
            )
            self.stdout.write('Created superuser: admin@example.com / admin')
        else:
            self.stdout.write('Superuser already exists')

        # 3. Products
        products_data = [
            {'name': 'Laptop', 'price': 1500.00, 'quantity': 50, 'description': 'High performance laptop'},
            {'name': 'Mouse', 'price': 25.50, 'quantity': 200, 'description': 'Wireless mouse'},
            {'name': 'Keyboard', 'price': 45.00, 'quantity': 150, 'description': 'Mechanical keyboard'},
            {'name': 'Monitor', 'price': 300.00, 'quantity': 80, 'description': '27 inch 4K monitor'},
            {'name': 'Headphones', 'price': 80.00, 'quantity': 100, 'description': 'Noise cancelling headphones'},
        ]
        
        created_products = []
        for p_data in products_data:
            product, created = Product.objects.get_or_create(name=p_data['name'], defaults=p_data)
            created_products.append(product)
            if created:
                self.stdout.write(f"Created product: {product.name}")

        # 4. Customers
        customers_data = [
            {'name': 'John Doe', 'email': 'john@example.com', 'phone': '1234567890'},
            {'name': 'Jane Smith', 'email': 'jane@example.com', 'phone': '0987654321'},
            {'name': 'Acme Corp', 'email': 'contact@acme.com', 'phone': '1112223333'},
            {'name': 'Globex', 'email': 'info@globex.com', 'phone': '4445556666'},
            {'name': 'Soylent', 'email': 'support@soylent.com', 'phone': '7778889999'},
        ]

        created_customers = []
        for c_data in customers_data:
            customer, created = Customer.objects.get_or_create(email=c_data['email'], defaults=c_data)
            created_customers.append(customer)
            if created:
                self.stdout.write(f"Created customer: {customer.name}")

        # 5. Invoices
        # Create some random invoices
        if Invoice.objects.count() < 5:
            admin_user = User.objects.get(email='admin@example.com')
            for _ in range(5):
                customer = random.choice(created_customers)
                invoice = Invoice.objects.create(
                    customer=customer,
                    total_amount=0,
                    status=random.choice(['pending', 'paid', 'refused']),
                    created_by=admin_user
                )

                # Add 1-3 random products
                total = Decimal(0)
                for _ in range(random.randint(1, 3)):
                    product = random.choice(created_products)
                    qty = random.randint(1, 5)
                    amount = Decimal(str(product.price)) * qty
                    
                    InvoiceProduct.objects.create(
                        invoice=invoice,
                        product=product,
                        quantity=qty,
                        amount=amount,
                        created_by=admin_user
                    )
                    total += amount

                invoice.total_amount = total
                invoice.save()
                self.stdout.write(f"Created invoice #{invoice.id} for {customer.name}")

        self.stdout.write(self.style.SUCCESS('Successfully seeded database'))
