from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import datetime, timedelta, date
from faker import Faker
import random
from accounts.models import User
from patients.models import Patient
from appointments.models import Appointment
from inventory.models import Medicine
from beds.models import Room, Bed
from billing.models import Bill, BillItem, Payment
from emr.models import MedicalRecord
from lab.models import LabTest, LabOrder
from staff.models import StaffProfile, Shift
from decimal import Decimal

fake = Faker()

class Command(BaseCommand):
    help = 'Populate database with demo data using Faker'

    def add_arguments(self, parser):
        parser.add_argument('--users', type=int, default=5, help='Number of users per role to create')

    def handle(self, *args, **kwargs):
        num_users = kwargs['users']
        self.stdout.write(f'Creating demo data with {num_users} users per role...')

        # Create admin users
        self.create_admin_users()

        # Create doctors
        doctors = self.create_doctors(num_users)

        # Create nurses
        nurses = self.create_nurses(num_users)

        # Create pharmacists
        pharmacists = self.create_pharmacists(num_users)

        # Create lab technicians
        labtechs = self.create_labtechs(num_users)

        # Create patients
        patients = self.create_patients(num_users)

        # Create rooms and beds
        rooms, beds = self.create_rooms_and_beds()

        # Create medicines
        self.create_medicines()

        # Create lab tests
        self.create_lab_tests()

        # Create shifts
        self.create_shifts()

        # Create appointments
        self.create_appointments(patients, doctors)

        self.stdout.write(self.style.SUCCESS('Demo data created successfully!'))

    def create_admin_users(self):
        admin_user, _ = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@medicare.com',
                'first_name': 'Admin',
                'last_name': 'User',
                'role': 'admin',
                'is_staff': True,
                'is_superuser': True,
                'phone': fake.phone_number()[:15],
                'address': fake.address(),
                'date_of_birth': fake.date_of_birth(minimum_age=30, maximum_age=50),
                'gender': random.choice(['male', 'female']),
            }
        )
        admin_user.set_password('admin123')
        admin_user.save()
        self.stdout.write('Created admin user')

    def create_doctors(self, count):
        doctors = []
        departments = ['emergency', 'cardiology', 'neurology', 'orthopedics', 'pediatrics', 'general']
        specializations = {
            'emergency': 'Emergency Medicine',
            'cardiology': 'Cardiology',
            'neurology': 'Neurology',
            'orthopedics': 'Orthopedics',
            'pediatrics': 'Pediatrics',
            'general': 'General Medicine',
        }

        for i in range(count):
            first_name = fake.first_name()
            last_name = fake.last_name()
            username = f'doctor{i+1}'
            department = random.choice(departments)

            user, created = User.objects.get_or_create(
                username=username,
                defaults={
                    'email': f'{username}@medicare.com',
                    'first_name': f'Dr. {first_name}',
                    'last_name': last_name,
                    'role': 'doctor',
                    'phone': fake.phone_number()[:15],
                    'address': fake.address(),
                    'date_of_birth': fake.date_of_birth(minimum_age=30, maximum_age=60),
                    'gender': random.choice(['male', 'female']),
                }
            )
            if created:
                user.set_password('doctor123')
                user.save()

            # Create staff profile for doctor
            StaffProfile.objects.get_or_create(
                user=user,
                defaults={
                    'employee_id': f'DOC{i+1:03d}',
                    'department': department,
                    'designation': 'Senior Physician' if i % 2 == 0 else 'Junior Physician',
                    'specialization': specializations.get(department, 'General Medicine'),
                    'qualification': random.choice(['MBBS, MD', 'MBBS, MS', 'MBBS, DM', 'MBBS']),
                    'experience_years': random.randint(2, 20),
                    'joining_date': fake.date_between(start_date='-10y', end_date='today'),
                }
            )
            doctors.append(user)
        self.stdout.write(f'Created {count} doctors')
        return doctors

    def create_nurses(self, count):
        nurses = []
        for i in range(count):
            username = f'nurse{i+1}'
            user, created = User.objects.get_or_create(
                username=username,
                defaults={
                    'email': f'{username}@medicare.com',
                    'first_name': fake.first_name_female(),
                    'last_name': fake.last_name(),
                    'role': 'nurse',
                    'phone': fake.phone_number()[:15],
                    'address': fake.address(),
                    'date_of_birth': fake.date_of_birth(minimum_age=22, maximum_age=50),
                    'gender': random.choice(['male', 'female']),
                }
            )
            if created:
                user.set_password('nurse123')
                user.save()

            StaffProfile.objects.get_or_create(
                user=user,
                defaults={
                    'employee_id': f'NUR{i+1:03d}',
                    'department': random.choice(['emergency', 'general', 'icu', 'pediatrics']),
                    'designation': 'Staff Nurse',
                    'qualification': random.choice(['B.Sc Nursing', 'GNM', 'ANM']),
                    'experience_years': random.randint(1, 15),
                    'joining_date': fake.date_between(start_date='-10y', end_date='today'),
                }
            )
            nurses.append(user)
        self.stdout.write(f'Created {count} nurses')
        return nurses

    def create_pharmacists(self, count):
        pharmacists = []
        for i in range(count):
            username = f'pharmacist{i+1}'
            user, created = User.objects.get_or_create(
                username=username,
                defaults={
                    'email': f'{username}@medicare.com',
                    'first_name': fake.first_name(),
                    'last_name': fake.last_name(),
                    'role': 'pharmacist',
                    'phone': fake.phone_number()[:15],
                    'address': fake.address(),
                    'date_of_birth': fake.date_of_birth(minimum_age=25, maximum_age=50),
                    'gender': random.choice(['male', 'female']),
                }
            )
            if created:
                user.set_password('pharma123')
                user.save()

            StaffProfile.objects.get_or_create(
                user=user,
                defaults={
                    'employee_id': f'PHA{i+1:03d}',
                    'department': 'pharmacy',
                    'designation': 'Pharmacist',
                    'qualification': random.choice(['B.Pharm', 'D.Pharm', 'M.Pharm']),
                    'experience_years': random.randint(1, 10),
                    'joining_date': fake.date_between(start_date='-10y', end_date='today'),
                }
            )
            pharmacists.append(user)
        self.stdout.write(f'Created {count} pharmacists')
        return pharmacists

    def create_labtechs(self, count):
        labtechs = []
        for i in range(count):
            username = f'labtech{i+1}'
            user, created = User.objects.get_or_create(
                username=username,
                defaults={
                    'email': f'{username}@medicare.com',
                    'first_name': fake.first_name(),
                    'last_name': fake.last_name(),
                    'role': 'labtech',
                    'phone': fake.phone_number()[:15],
                    'address': fake.address(),
                    'date_of_birth': fake.date_of_birth(minimum_age=25, maximum_age=50),
                    'gender': random.choice(['male', 'female']),
                }
            )
            if created:
                user.set_password('lab123')
                user.save()

            StaffProfile.objects.get_or_create(
                user=user,
                defaults={
                    'employee_id': f'LAB{i+1:03d}',
                    'department': 'laboratory',
                    'designation': 'Lab Technician',
                    'qualification': random.choice(['B.Sc MLT', 'DMLT', 'M.Sc MLT']),
                    'experience_years': random.randint(1, 10),
                    'joining_date': fake.date_between(start_date='-10y', end_date='today'),
                }
            )
            labtechs.append(user)
        self.stdout.write(f'Created {count} lab technicians')
        return labtechs

    def create_patients(self, count):
        patients = []
        blood_groups = ['A+', 'A-', 'B+', 'B-', 'O+', 'O-', 'AB+', 'AB-']
        patient_types = ['opd', 'ipd']

        for i in range(count):
            username = f'patient{i+1}'
            gender = random.choice(['male', 'female'])
            first_name = fake.first_name_male() if gender == 'male' else fake.first_name_female()

            user, created = User.objects.get_or_create(
                username=username,
                defaults={
                    'email': f'{username}@medicare.com',
                    'first_name': first_name,
                    'last_name': fake.last_name(),
                    'role': 'patient',
                    'phone': fake.phone_number()[:15],
                    'address': fake.address(),
                    'date_of_birth': fake.date_of_birth(minimum_age=1, maximum_age=80),
                    'gender': gender,
                }
            )
            if created:
                user.set_password('patient123')
                user.save()

            patient_type = random.choice(patient_types)
            patient, created = Patient.objects.get_or_create(
                user=user,
                defaults={
                    'patient_id': f'PAT{i+1:03d}',
                    'blood_group': random.choice(blood_groups),
                    'emergency_contact': fake.phone_number()[:15],
                    'medical_history': fake.sentence(nb_words=10),
                    'allergies': random.choice(['None', 'Penicillin', 'Sulfa', 'Latex', 'Peanuts']),
                    'patient_type': patient_type,
                    'admission_date': timezone.now() if patient_type == 'ipd' else None,
                }
            )
            patients.append(patient)
        self.stdout.write(f'Created {count} patients')
        return patients

    def create_rooms_and_beds(self):
        rooms = []
        beds = []
        for floor in range(1, 4):
            for room_num in range(1, 6):
                room_number = f"{floor}0{room_num}"
                room, _ = Room.objects.get_or_create(
                    room_number=room_number,
                    defaults={
                        'room_type': 'general' if room_num <= 3 else ('private' if room_num == 4 else 'icu'),
                        'floor': floor,
                        'capacity': 4 if room_num <= 3 else (1 if room_num == 4 else 2),
                        'rate_per_day': Decimal('500') if room_num <= 3 else (Decimal('1500') if room_num == 4 else Decimal('3000')),
                    }
                )
                rooms.append(room)

                for bed_num in range(1, room.capacity + 1):
                    bed, _ = Bed.objects.get_or_create(
                        room=room,
                        bed_number=f"B{bed_num}",
                        defaults={'status': 'available'}
                    )
                    beds.append(bed)
        self.stdout.write(f'Created {len(rooms)} rooms and {len(beds)} beds')
        return rooms, beds

    def create_medicines(self):
        medicines_data = [
            {'name': 'Paracetamol', 'category': 'tablet', 'manufacturer': 'MediPharm', 'batch': 'PAR2024001', 'qty': 500, 'price': '5.00'},
            {'name': 'Amoxicillin', 'category': 'capsule', 'manufacturer': 'HealthCare Ltd', 'batch': 'AMO2024001', 'qty': 200, 'price': '15.00'},
            {'name': 'Ibuprofen', 'category': 'tablet', 'manufacturer': 'MediPharm', 'batch': 'IBU2024001', 'qty': 300, 'price': '8.00'},
            {'name': 'Cough Syrup', 'category': 'syrup', 'manufacturer': 'HealthCare Ltd', 'batch': 'COU2024001', 'qty': 100, 'price': '75.00'},
            {'name': 'Insulin Injection', 'category': 'injection', 'manufacturer': 'BioPharma', 'batch': 'INS2024001', 'qty': 50, 'price': '250.00'},
        ]

        for med_data in medicines_data:
            Medicine.objects.get_or_create(
                name=med_data['name'],
                batch_number=med_data['batch'],
                defaults={
                    'generic_name': med_data['name'],
                    'category': med_data['category'],
                    'manufacturer': med_data['manufacturer'],
                    'quantity': med_data['qty'],
                    'unit_price': Decimal(med_data['price']),
                    'expiry_date': date.today() + timedelta(days=365),
                    'minimum_stock_level': 20,
                }
            )
        self.stdout.write('Created medicines')

    def create_lab_tests(self):
        lab_tests_data = [
            {'code': 'CBC', 'name': 'Complete Blood Count', 'price': '300.00', 'range': '4500-11000/µL'},
            {'code': 'BSL', 'name': 'Blood Sugar Level', 'price': '150.00', 'range': '70-100 mg/dL'},
            {'code': 'LFT', 'name': 'Liver Function Test', 'price': '500.00', 'range': 'Various'},
            {'code': 'XRAY', 'name': 'X-Ray Chest', 'price': '400.00', 'range': 'N/A'},
        ]

        for test_data in lab_tests_data:
            LabTest.objects.get_or_create(
                test_code=test_data['code'],
                defaults={
                    'test_name': test_data['name'],
                    'price': Decimal(test_data['price']),
                    'normal_range': test_data['range'],
                }
            )
        self.stdout.write('Created lab tests')

    def create_shifts(self):
        Shift.objects.get_or_create(
            name='Morning',
            defaults={
                'start_time': datetime.strptime('08:00', '%H:%M').time(),
                'end_time': datetime.strptime('14:00', '%H:%M').time(),
            }
        )

        Shift.objects.get_or_create(
            name='Evening',
            defaults={
                'start_time': datetime.strptime('14:00', '%H:%M').time(),
                'end_time': datetime.strptime('20:00', '%H:%M').time(),
            }
        )

        Shift.objects.get_or_create(
            name='Night',
            defaults={
                'start_time': datetime.strptime('20:00', '%H:%M').time(),
                'end_time': datetime.strptime('08:00', '%H:%M').time(),
            }
        )
        self.stdout.write('Created shifts')

    def create_appointments(self, patients, doctors):
        reasons = ['General checkup', 'Fever', 'Headache', 'Stomach pain', 'Back pain', 'Follow-up visit']
        statuses = ['scheduled', 'completed', 'cancelled']

        for patient in patients:
            for i, doctor in enumerate(doctors[:2]):  # Create appointments with first 2 doctors
                appt_date = date.today() + timedelta(days=random.randint(0, 7))
                Appointment.objects.get_or_create(
                    patient=patient,
                    doctor=doctor,
                    appointment_date=appt_date,
                    appointment_time=datetime.strptime(f'{random.randint(9, 17):02d}:00', '%H:%M').time(),
                    defaults={
                        'token_number': f'T{random.randint(100, 999)}',
                        'reason': random.choice(reasons),
                        'status': random.choice(statuses),
                    }
                )
        self.stdout.write('Created appointments')
