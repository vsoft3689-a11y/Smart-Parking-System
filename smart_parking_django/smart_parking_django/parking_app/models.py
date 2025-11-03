from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone


# ---------------------------
# Custom User Model
# ---------------------------
class User(AbstractUser):
    VEHICLE_MAX = 50
    ROLE_CHOICES = (
        ('user', 'User'),
        ('admin', 'Admin'),
    )

    vehicle_number = models.CharField(max_length=VEHICLE_MAX, blank=True, null=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='user')

    def __str__(self):
        return f"{self.username} ({self.email})"


# ---------------------------
# Parking Slot Model
# ---------------------------
class ParkingSlot(models.Model):
    SLOT_STATUS = (
        ('available', 'Available'),
        ('booked', 'Booked'),
    )

    slot_number = models.CharField(max_length=20, unique=True)
    location = models.CharField(max_length=100, blank=True, null=True)
    status = models.CharField(max_length=10, choices=SLOT_STATUS, default='available')

    def __str__(self):
        return f"Slot {self.slot_number} - {self.status}"


# ---------------------------
# Booking Model
# ---------------------------
class Booking(models.Model):
    BOOKING_STATUS = (
        ('active', 'Active'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    slot = models.ForeignKey(ParkingSlot, on_delete=models.CASCADE, related_name='bookings')
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    status = models.CharField(max_length=10, choices=BOOKING_STATUS, default='active')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Booking {self.pk} - {self.user.username} - {self.slot.slot_number}"

    # ---------------------------
    # Utility: Auto-expire check
    # ---------------------------
    def check_and_expire(self):
        """Mark booking as cancelled if end time has passed."""
        now = timezone.now()
        if self.status == 'active' and self.end_time < now:
            self.status = 'cancelled'
            self.save()
            # Set slot as available if no active bookings exist
            if not Booking.objects.filter(slot=self.slot, status='active').exists():
                self.slot.status = 'available'
                self.slot.save()
