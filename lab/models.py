from django.db import models
from django.conf import settings

class LabTest(models.Model):
    test_code = models.CharField(max_length=20, unique=True)
    test_name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    normal_range = models.CharField(max_length=200, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'lab_tests'
        ordering = ['test_name']
    
    def __str__(self):
        return f"{self.test_code} - {self.test_name}"

class LabOrder(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('sample_collected', 'Sample Collected'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    order_number = models.CharField(max_length=20, unique=True)
    patient = models.ForeignKey('patients.Patient', on_delete=models.CASCADE, related_name='lab_orders')
    test = models.ForeignKey(LabTest, on_delete=models.CASCADE)
    ordered_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='ordered_tests')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    sample_collected_at = models.DateTimeField(blank=True, null=True)
    result = models.TextField(blank=True, null=True)
    result_value = models.CharField(max_length=100, blank=True, null=True)
    result_file = models.FileField(upload_to='lab_results/', blank=True, null=True)
    technician = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='conducted_tests')
    completed_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    notes = models.TextField(blank=True, null=True)
    
    class Meta:
        db_table = 'lab_orders'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.order_number} - {self.test.test_name} for {self.patient}"
