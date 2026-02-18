from django.db import models
from django.conf import settings

class StaffProfile(models.Model):
    DEPARTMENT_CHOICES = [
        ('emergency', 'Emergency'),
        ('cardiology', 'Cardiology'),
        ('neurology', 'Neurology'),
        ('orthopedics', 'Orthopedics'),
        ('pediatrics', 'Pediatrics'),
        ('general', 'General'),
        ('pharmacy', 'Pharmacy'),
        ('laboratory', 'Laboratory'),
        ('administration', 'Administration'),
        ('other', 'Other'),
    ]
    
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='staff_profile')
    employee_id = models.CharField(max_length=20, unique=True)
    department = models.CharField(max_length=20, choices=DEPARTMENT_CHOICES)
    designation = models.CharField(max_length=100)
    specialization = models.CharField(max_length=200, blank=True, null=True)
    qualification = models.TextField(blank=True, null=True)
    experience_years = models.IntegerField(default=0)
    joining_date = models.DateField()
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'staff_profiles'
        ordering = ['user__first_name']
    
    def __str__(self):
        return f"{self.employee_id} - {self.user.get_full_name()}"

class Attendance(models.Model):
    STATUS_CHOICES = [
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('half_day', 'Half Day'),
        ('leave', 'Leave'),
    ]
    
    staff = models.ForeignKey(StaffProfile, on_delete=models.CASCADE, related_name='attendance_records')
    date = models.DateField()
    check_in = models.TimeField(blank=True, null=True)
    check_out = models.TimeField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='present')
    notes = models.TextField(blank=True, null=True)
    
    class Meta:
        db_table = 'attendance'
        ordering = ['-date']
        unique_together = ['staff', 'date']
    
    def __str__(self):
        return f"{self.staff.user.get_full_name()} - {self.date} ({self.status})"

class Shift(models.Model):
    name = models.CharField(max_length=50)
    start_time = models.TimeField()
    end_time = models.TimeField()
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'shifts'
        ordering = ['start_time']
    
    def __str__(self):
        return f"{self.name} ({self.start_time} - {self.end_time})"

class StaffShift(models.Model):
    staff = models.ForeignKey(StaffProfile, on_delete=models.CASCADE, related_name='shift_assignments')
    shift = models.ForeignKey(Shift, on_delete=models.CASCADE)
    date = models.DateField()
    
    class Meta:
        db_table = 'staff_shifts'
        ordering = ['-date']
        unique_together = ['staff', 'date']
    
    def __str__(self):
        return f"{self.staff.user.get_full_name()} - {self.shift.name} on {self.date}"
