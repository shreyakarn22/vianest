from django.db import models
from django.utils import timezone

class TravelOption(models.Model):
    TYPE_CHOICES = [
        ('FLIGHT', 'Flight'),
        ('TRAIN', 'Train'),
        ('BUS', 'Bus'),
    ]
    travel_id = models.CharField(max_length=30, unique=True)
    travel_type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    date_time = models.DateTimeField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    available_seats = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['-date_time']

    def __str__(self):
        return f"{self.travel_id} - {self.get_travel_type_display()} {self.source}→{self.destination}"
    
    def save(self, *args, **kwargs):
        # Ensure datetime is timezone-aware
        if timezone.is_naive(self.date_time):
            self.date_time = timezone.make_aware(self.date_time)
        super().save(*args, **kwargs)
    
    def is_upcoming(self):
        """Check if travel is in the future"""
        return self.date_time > timezone.now()
    
    def get_status_color(self):
        """Get Bootstrap color class based on availability"""
        if self.available_seats == 0:
            return 'danger'
        elif self.available_seats <= 5:
            return 'warning'
        return 'success'
