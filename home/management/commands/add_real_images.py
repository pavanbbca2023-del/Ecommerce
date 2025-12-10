from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from home.models import Product
from PIL import Image, ImageDraw
from io import BytesIO
import random


class Command(BaseCommand):
    help = 'Generate enhanced product images locally'

    def generate_product_image(self, product_name, category_name):
        """Generate a professional-looking product image"""
        # Color scheme for categories
        colors = {
            'Electronics': {'bg': (52, 73, 94), 'accent': (46, 204, 113)},
            'Clothing': {'bg': (155, 89, 182), 'accent': (241, 196, 15)},
            'Books': {'bg': (41, 128, 185), 'accent': (236, 240, 241)},
            'Home & Garden': {'bg': (46, 139, 87), 'accent': (244, 208, 63)},
        }
        
        color_scheme = colors.get(category_name, {'bg': (52, 152, 219), 'accent': (52, 152, 219)})
        bg_color = color_scheme['bg']
        accent_color = color_scheme['accent']
        
        # Create image
        width, height = 400, 400
        img = Image.new('RGB', (width, height), bg_color)
        draw = ImageDraw.Draw(img)
        
        # Add accent rectangle at bottom
        rect_height = 150
        draw.rectangle(
            [(0, height - rect_height), (width, height)],
            fill=accent_color
        )
        
        # Add product name text (centered)
        text = product_name
        bbox = draw.textbbox((0, 0), text)
        text_width = bbox[2] - bbox[0]
        text_x = (width - text_width) // 2
        text_y = (height - rect_height) // 2 + 40
        
        # Draw text with shadow effect
        draw.text((text_x + 2, text_y + 2), text, fill=(0, 0, 0))
        draw.text((text_x, text_y), text, fill=(255, 255, 255))
        
        # Add decorative circles
        circle_color = (random.randint(100, 200), random.randint(100, 200), random.randint(100, 200))
        draw.ellipse([(50, 30), (120, 100)], fill=circle_color, outline=(255, 255, 255), width=3)
        draw.ellipse([(280, 50), (350, 120)], fill=circle_color, outline=(255, 255, 255), width=3)
        
        return img

    def handle(self, *args, **options):
        self.stdout.write('Generating enhanced product images...')
        success_count = 0
        
        products = Product.objects.all()
        for product in products:
            try:
                # Get category name
                category_name = product.category.name if product.category else 'Electronics'
                
                # Generate image
                img = self.generate_product_image(product.name, category_name)
                
                # Save to product
                img_io = BytesIO()
                img.save(img_io, format='PNG')
                img_io.seek(0)
                
                filename = f"{product.slug}.png"
                product.image.save(filename, ContentFile(img_io.getvalue()), save=True)
                
                self.stdout.write(self.style.SUCCESS(f'✓ Generated image for {product.name}'))
                success_count += 1
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'✗ Error with {product.name}: {e}'))

        self.stdout.write(self.style.SUCCESS(f'\nSuccessfully generated {success_count} product images!'))
        self.stdout.write('\n📝 To upload your own original images:')
        self.stdout.write('1. Go to http://127.0.0.1:8000/admin/')
        self.stdout.write('2. Login with credentials (admin/admin123)')
        self.stdout.write('3. Click "Products" and edit each product')
        self.stdout.write('4. Upload your own product images in the "Image" field')
