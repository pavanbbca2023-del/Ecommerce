import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from django.contrib.auth.models import User

# Check if admin already exists
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print('Superuser "admin" created successfully!')
    print('Username: admin')
    print('Password: admin123')
else:
    print('Superuser "admin" already exists!')
