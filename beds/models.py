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
