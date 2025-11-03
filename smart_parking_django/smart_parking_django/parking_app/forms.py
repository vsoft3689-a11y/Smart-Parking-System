from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.utils import timezone
from .models import User, Booking, ParkingSlot


# ---------------------------
# User Registration Form
# ---------------------------
class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    vehicle_number = forms.CharField(required=False, max_length=50)

    class Meta:
        model = User
        fields = ('username', 'email', 'vehicle_number', 'password1', 'password2')


# ---------------------------
# Login Form
# ---------------------------
class LoginForm(AuthenticationForm):
    username = forms.CharField(label='Username or Email')


# ---------------------------
# Parking Slot Form (Admin)
# ---------------------------
class ParkingSlotForm(forms.ModelForm):
    class Meta:
        model = ParkingSlot
        fields = ('slot_number', 'location', 'status')


# ---------------------------
# Booking Form (User)
# ---------------------------
class BookingForm(forms.ModelForm):
    start_time = forms.DateTimeField(
        widget=forms.DateTimeInput(
            attrs={'type': 'datetime-local', 'class': 'form-control'}
        ),
        label="Start Time"
    )

    end_time = forms.DateTimeField(
        widget=forms.DateTimeInput(
            attrs={'type': 'datetime-local', 'class': 'form-control'}
        ),
        label="End Time"
    )

    class Meta:
        model = Booking
        fields = ('slot', 'start_time', 'end_time')

    def clean(self):
        cleaned_data = super().clean()
        start_time = cleaned_data.get('start_time')
        end_time = cleaned_data.get('end_time')

        # Get current local time (Asia/Kolkata)
        now = timezone.localtime(timezone.now())

        # Convert naive datetime (HTML input) to aware datetime
        tz = timezone.get_current_timezone()
        if start_time and timezone.is_naive(start_time):
            start_time = timezone.make_aware(start_time, tz)
            cleaned_data['start_time'] = start_time

        if end_time and timezone.is_naive(end_time):
            end_time = timezone.make_aware(end_time, tz)
            cleaned_data['end_time'] = end_time

        # ✅ Fix: round to minutes to avoid microsecond mismatches
        now_rounded = now.replace(second=0, microsecond=0)
        start_rounded = start_time.replace(second=0, microsecond=0) if start_time else None

        # ✅ Ensure start time is not before current minute
        if start_rounded and start_rounded < now_rounded:
            raise forms.ValidationError(
                "Start time cannot be in the past. Please select current or future time."
            )

        # ✅ Ensure end time is after start time
        if start_time and end_time and end_time <= start_time:
            raise forms.ValidationError("End time must be after the start time.")

        return cleaned_data
