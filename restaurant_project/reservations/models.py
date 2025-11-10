from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Table(models.Model):
    TABLE_TYPES = [
        ('2_seater', '2 Seater'),
        ('4_seater', '4 Seater'),
        ('6_seater', '6 Seater'),
        ('family', 'Family (8+)'),
    ]
    
    number = models.CharField(max_length=10, unique=True)
    table_type = models.CharField(max_length=20, choices=TABLE_TYPES)
    capacity = models.IntegerField()
    is_available = models.BooleanField(default=True)
    
    def __str__(self):
        return f"Table {self.number} ({self.table_type})"

class Reservation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    table = models.ForeignKey(Table, on_delete=models.CASCADE)
    reservation_date = models.DateField()
    reservation_time = models.TimeField()
    duration = models.IntegerField(help_text="Duration in hours", default=2)
    number_of_guests = models.IntegerField()
    special_requests = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Reservation for {self.user.username} on {self.reservation_date}"