from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from home.models import Category, Product
from PIL import Image
import io

class Command(BaseCommand):
    help = 'Populate database with sample products and categories'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample categories and products...')
        
        # Create Categories
        categories_data = [
            {'name': 'Electronics', 'description': 'Electronic devices and gadgets'},
            {'name': 'Clothing', 'description': 'Apparel and fashion items'},
            {'name': 'Books', 'description': 'Physical and digital books'},
            {'name': 'Home & Garden', 'description': 'Home decoration and garden supplies'},
        ]
        
        categories = {}
        for cat_data in categories_data:
            cat, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description']}
            )
            categories[cat_data['name']] = cat
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created category: {cat.name}'))
        
        # Create sample products
        products_data = [
            {
                'name': 'Wireless Headphones',
                'category': 'Electronics',
                'description': 'High-quality wireless headphones with noise cancellation',
                'price': 79.99,
                'stock': 15
            },
            {
                'name': 'Smart Watch',
                'category': 'Electronics',
                'description': 'Feature-rich smartwatch with fitness tracking',
                'price': 199.99,
                'stock': 10
            },
            {
                'name': 'USB-C Cable',
                'category': 'Electronics',
                'description': 'Durable 6ft USB-C charging and data cable',
                'price': 12.99,
                'stock': 50
            },
            {
                'name': 'T-Shirt',
                'category': 'Clothing',
                'description': 'Comfortable 100% cotton t-shirt',
                'price': 19.99,
                'stock': 30
            },
            {
                'name': 'Jeans',
                'category': 'Clothing',
                'description': 'Classic blue denim jeans',
                'price': 49.99,
                'stock': 20
            },
            {
                'name': 'Python Programming',
                'category': 'Books',
                'description': 'Complete guide to Python programming',
                'price': 29.99,
                'stock': 25
            },
            {
                'name': 'Django Web Development',
                'category': 'Books',
                'description': 'Master Django framework for web development',
                'price': 39.99,
                'stock': 18
            },
            {
                'name': 'Plant Pot',
                'category': 'Home & Garden',
                'description': 'Ceramic decorative plant pot',
                'price': 24.99,
                'stock': 40
            },
        ]
        
        # Create products
        for prod_data in products_data:
            prod, created = Product.objects.get_or_create(
                name=prod_data['name'],
                defaults={
                    'category': categories[prod_data['category']],
                    'description': prod_data['description'],
                    'price': prod_data['price'],
                    'stock': prod_data['stock'],
                    'is_active': True
                }
            )
            
            if created and prod.image.name == '':
                # Generate a simple colored image
                img = Image.new('RGB', (400, 400), color=self.get_color_for_category(prod_data['category']))
                img_io = io.BytesIO()
                img.save(img_io, 'PNG')
                img_io.seek(0)
                
                filename = f"{prod_data['name'].lower().replace(' ', '_')}.png"
                prod.image.save(filename, ContentFile(img_io.getvalue()), save=True)
                self.stdout.write(self.style.SUCCESS(f'Created product: {prod.name} with image'))
            elif created:
                self.stdout.write(self.style.SUCCESS(f'Created product: {prod.name}'))
        
        self.stdout.write(self.style.SUCCESS('Successfully populated database!'))
    
    def get_color_for_category(self, category_name):
        """Return a color based on category"""
        colors = {
            'Electronics': (52, 152, 219),    # Blue
            'Clothing': (155, 89, 182),       # Purple
            'Books': (230, 126, 34),          # Orange
            'Home & Garden': (46, 204, 113),  # Green
        }
        return colors.get(category_name, (100, 100, 100))
