from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from home.models import Product
from PIL import Image, ImageDraw, ImageFont
import io
import random


class Command(BaseCommand):
    help = 'Generate and add images to products that are missing them'

    def handle(self, *args, **options):
        self.stdout.write('Generating images for products...')
        
        products_without_images = Product.objects.filter(image='')
        count = 0
        
        for product in products_without_images:
            # Generate a colorful image with product name
            img = self._create_product_image(product)
            
            # Save image
            filename = f"{product.name.lower().replace(' ', '_')}.png"
            product.image.save(filename, ContentFile(img.getvalue()), save=True)
            count += 1
            self.stdout.write(self.style.SUCCESS(f'Added image for: {product.name}'))
        
        self.stdout.write(self.style.SUCCESS(f'Successfully added {count} images!'))
    
    def _create_product_image(self, product):
        """Create a colorful image for the product"""
        # Random gradient colors based on category
        colors = {
            'Electronics': [(52, 152, 219), (41, 128, 185)],
            'Clothing': [(155, 89, 182), (142, 68, 173)],
            'Books': [(230, 126, 34), (211, 84, 0)],
            'Home & Garden': [(46, 204, 113), (39, 174, 96)],
        }
        
        cat_name = product.category.name
        color_pair = colors.get(cat_name, [(100, 100, 100), (80, 80, 80)])
        
        # Create image with gradient background
        img = Image.new('RGB', (400, 400), color=color_pair[0])
        draw = ImageDraw.Draw(img)
        
        # Draw gradient effect
        for i in range(400):
            r = int(color_pair[0][0] + (color_pair[1][0] - color_pair[0][0]) * (i / 400))
            g = int(color_pair[0][1] + (color_pair[1][1] - color_pair[0][1]) * (i / 400))
            b = int(color_pair[0][2] + (color_pair[1][2] - color_pair[0][2]) * (i / 400))
            draw.rectangle([(0, i), (400, i+1)], fill=(r, g, b))
        
        # Add product name text
        text = product.name
        # Try to use default font, fall back to default if not available
        try:
            font = ImageFont.truetype("arial.ttf", 36)
        except:
            font = ImageFont.load_default()
        
        # Get text bounding box and center it
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        position = ((400 - text_width) // 2, (400 - text_height) // 2)
        
        # Draw text with white color
        draw.text(position, text, font=font, fill=(255, 255, 255))
        
        # Save to BytesIO
        img_io = io.BytesIO()
        img.save(img_io, 'PNG')
        img_io.seek(0)
        
        return img_io
