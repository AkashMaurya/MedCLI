import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'medicare_config.settings')
django.setup()

from accounts.models import User

# Create users
admin_user = User.objects.create_user(username='admin', password='admin123', email='admin@medicare.com', first_name='Admin', last_name='User', role='admin')
admin_user.is_staff = True
admin_user.is_superuser = True
admin_user.save()

User.objects.create_user(username='doctor1', password='doctor123', email='doctor1@medicare.com', first_name='Dr. John', last_name='Smith', role='doctor')
User.objects.create_user(username='nurse1', password='nurse123', email='nurse1@medicare.com', first_name='Mary', last_name='Johnson', role='nurse')
User.objects.create_user(username='patient1', password='patient123', email='patient1@medicare.com', first_name='Alice', last_name='Williams', role='patient')
User.objects.create_user(username='pharmacist1', password='pharma123', email='pharmacist1@medicare.com', first_name='Robert', last_name='Brown', role='pharmacist')
User.objects.create_user(username='labtech1', password='lab123', email='labtech1@medicare.com', first_name='Sarah', last_name='Davis', role='labtech')

print("Demo users created!")
print(f"Total users: {User.objects.count()}")
