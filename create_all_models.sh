#!/bin/bash

# Inventory models
cat > inventory/models.py << 'EOF'
from django.db import models
from django.utils import timezone

class Medicine(models.Model):
    CATEGORY_CHOICES = [
        ('tablet', 'Tablet'),
        ('syrup', 'Syrup'),
        ('injection', 'Injection'),
        ('capsule', 'Capsule'),
        ('ointment', 'Ointment'),
        ('other', 'Other'),
    ]
    
    name = models.CharField(max_length=200)
    generic_name = models.CharField(max_length=200, blank=True, null=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    manufacturer = models.CharField(max_length=200)
    batch_number = models.CharField(max_length=50)
    quantity = models.IntegerField(default=0)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    expiry_date = models.DateField()
    description = models.TextField(blank=True, null=True)
    minimum_stock_level = models.IntegerField(default=10)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'medicines'
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} ({self.batch_number})"
    
    @property
    def is_low_stock(self):
        return self.quantity <= self.minimum_stock_level
    
    @property
    def is_expired(self):
        return self.expiry_date < timezone.now().date()
    
    @property
    def is_expiring_soon(self):
        days_until_expiry = (self.expiry_date - timezone.now().date()).days
        return 0 < days_until_expiry <= 30

class MedicineDispense(models.Model):
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE, related_name='dispenses')
    patient = models.ForeignKey('patients.Patient', on_delete=models.CASCADE, related_name='medicine_dispenses')
    quantity = models.IntegerField()
    dispensed_by = models.ForeignKey('accounts.User', on_delete=models.CASCADE)
    dispensed_at = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True, null=True)
    
    class Meta:
        db_table = 'medicine_dispenses'
        ordering = ['-dispensed_at']
    
    def __str__(self):
        return f"{self.medicine.name} - {self.quantity} units to {self.patient}"
EOF

# Beds models
cat > beds/models.py << 'EOF'
from django.db import models

class Room(models.Model):
    ROOM_TYPE_CHOICES = [
        ('icu', 'ICU'),
        ('general', 'General Ward'),
        ('private', 'Private Room'),
        ('semi_private', 'Semi-Private Room'),
        ('emergency', 'Emergency'),
    ]
    
    room_number = models.CharField(max_length=10, unique=True)
    room_type = models.CharField(max_length=20, choices=ROOM_TYPE_CHOICES)
    floor = models.IntegerField()
    capacity = models.IntegerField(default=1)
    rate_per_day = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'rooms'
        ordering = ['floor', 'room_number']
    
    def __str__(self):
        return f"Room {self.room_number} ({self.get_room_type_display()})"
    
    @property
    def available_beds(self):
        return self.beds.filter(status='available').count()
    
    @property
    def occupied_beds(self):
        return self.beds.filter(status='occupied').count()

class Bed(models.Model):
    STATUS_CHOICES = [
        ('available', 'Available'),
        ('occupied', 'Occupied'),
        ('maintenance', 'Under Maintenance'),
        ('reserved', 'Reserved'),
    ]
    
    bed_number = models.CharField(max_length=10)
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='beds')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'beds'
        ordering = ['room', 'bed_number']
        unique_together = ['room', 'bed_number']
    
    def __str__(self):
        return f"Bed {self.bed_number} in {self.room.room_number}"
EOF

# Continue in next command...
chmod +x create_all_models.sh
