import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'medicare_config.settings')
django.setup()

from accounts.models import User
from patients.models import Patient
from appointments.models import Appointment
from inventory.models import Medicine
from beds.models import Bed, Room

users = User.objects.all()
print(f"Total users: {users.count()}")
for user in users:
    print(f"- {user.username} ({user.role})")

print(f"\nTotal patients: {Patient.objects.count()}")
print(f"Total appointments: {Appointment.objects.count()}")
print(f"Total medicines: {Medicine.objects.count()}")
print(f"Total rooms: {Room.objects.count()}")
print(f"Total beds: {Bed.objects.count()}")
