from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


class Trip(models.Model):
    """Main object in tha database to register a delivery"""
    STATUS_CHOICES = [
        ('planned', 'Planned'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    # infor inputs
    driver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='deliveries')
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='planned')

    # location inputs
    current_location_lat = models.DecimalField(max_digits=10, decimal_places=6)
    current_location_lng = models.DecimalField(max_digits=10, decimal_places=6)
    pickup_location_lat = models.DecimalField(max_digits=10, decimal_places=6)
    pickup_location_lng = models.DecimalField(max_digits=10, decimal_places=6)
    dropoff_location_lat = models.DecimalField(max_digits=10, decimal_places=6)
    dropoff_location_lng = models.DecimalField(max_digits=10, decimal_places=6)
    current_cycle_used = models.DecimalField(
        max_digits=4, 
        decimal_places=1,
        validators=[MinValueValidator(0), MaxValueValidator(70)],
        help_text="Hours used in current 70-hour cycle"
    )

    class Meta:
        ordering = ['-created']
    
    def __str__(self):
        return f"Trip {self.id} - {self.driver.username}"


class ELDLogs(models.Model):
    """Class to use along with the trip class to register times of duty"""
    LOG_TYPE_CHOICES = [
        ('off_duty', 'Off Duty'),
        ('sleeper_berth', 'Sleeper Berth'),
        ('driving', 'Driving'),
        ('on_duty', 'On Duty (Not Driving)'),
    ]
    
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='logs')
    log_type = models.CharField(max_length=20, choices=LOG_TYPE_CHOICES)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    duration_hours = models.DecimalField(max_digits=4, decimal_places=2)
    location_lat = models.DecimalField(max_digits=9, decimal_places=6, null=True)
    location_lng = models.DecimalField(max_digits=9, decimal_places=6, null=True)
    remarks = models.TextField(blank=True)
    
    class Meta:
        ordering = ['start_time']
    
    def __str__(self):
        return f"{self.log_type} - {self.start_time.date()}"


class FuelStop(models.Model):
    """Class to register Fuel Stops"""
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='fuel_stops')
    location_name = models.CharField(max_length=200)
    location_lat = models.DecimalField(max_digits=9, decimal_places=6)
    location_lng = models.DecimalField(max_digits=9, decimal_places=6)
    odometer_reading = models.IntegerField()
    gallons = models.DecimalField(max_digits=6, decimal_places=2)
    timestamp = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Fuel at {self.location_name}"

class DailyLogSheet(models.Model):
    """Class to register the main document"""
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='daily_logs')
    date = models.DateField()
    driver_name = models.CharField(max_length=100)
    total_miles = models.DecimalField(max_digits=6, decimal_places=2)
    
    # ELD Hours Summary
    driving_hours = models.DecimalField(max_digits=4, decimal_places=2)
    on_duty_hours = models.DecimalField(max_digits=4, decimal_places=2)
    off_duty_hours = models.DecimalField(max_digits=4, decimal_places=2)
    sleeper_berth_hours = models.DecimalField(max_digits=4, decimal_places=2)
    
    # Violations/Notes
    violations = models.TextField(blank=True)
    notes = models.TextField(blank=True)
    
    class Meta:
        ordering = ['date']
    
    def __str__(self):
        return f"Log Sheet - {self.date} - {self.driver_name}"

