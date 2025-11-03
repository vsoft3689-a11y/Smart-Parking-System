from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.utils import timezone
from django.db.models import Q

from .forms import RegisterForm, LoginForm, ParkingSlotForm, BookingForm
from .models import ParkingSlot, Booking, User


# ---------------------------
# Home Page
# ---------------------------
def home(request):
    return render(request, 'index.html')


# ---------------------------
# User Registration
# ---------------------------
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.role = 'user'  # default role
            user.save()
            login(request, user)
            messages.success(request, 'Registration successful! Welcome to Smart Parking System.')
            return redirect('user_dashboard')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})


# ---------------------------
# User Login
# ---------------------------
def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')

            if user.role == 'admin' or user.is_staff:
                return redirect('admin_dashboard')
            return redirect('user_dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})


# ---------------------------
# Logout
# ---------------------------
@login_required
def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')


# ---------------------------
# Helper Function
# ---------------------------
def is_admin(user):
    return user.role == 'admin' or user.is_staff


# ---------------------------
# User Dashboard
# ---------------------------
@login_required
def user_dashboard(request):
    now = timezone.localtime(timezone.now())  # ✅ Always use local time

    # ✅ Auto-cancel expired bookings for this user
    expired_bookings = Booking.objects.filter(
        user=request.user, status='active', end_time__lt=now
    )
    for booking in expired_bookings:
        booking.status = 'cancelled'
        booking.save()
        # Release slot if no active bookings left
        if not Booking.objects.filter(slot=booking.slot, status='active').exists():
            booking.slot.status = 'available'
            booking.slot.save()

    slots = ParkingSlot.objects.all().order_by('slot_number')
    user_bookings = Booking.objects.filter(user=request.user).order_by('-created_at')

    return render(request, 'user_dashboard.html', {
        'slots': slots,
        'bookings': user_bookings,
    })


# ---------------------------
# Book Slot (User)
# ---------------------------
@login_required
def book_slot(request, slot_id=None):
    slot = get_object_or_404(ParkingSlot, pk=slot_id) if slot_id else None

    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            slot = booking.slot
            tz = timezone.get_current_timezone()
            now = timezone.localtime(timezone.now())

            # Convert HTML datetimes to aware
            if timezone.is_naive(booking.start_time):
                booking.start_time = timezone.make_aware(booking.start_time, tz)
            if timezone.is_naive(booking.end_time):
                booking.end_time = timezone.make_aware(booking.end_time, tz)

            # ✅ Fix: round both to minute precision
            now_rounded = now.replace(second=0, microsecond=0)
            start_rounded = booking.start_time.replace(second=0, microsecond=0)
            end_rounded = booking.end_time.replace(second=0, microsecond=0)

            # ✅ Validation
            if start_rounded < now_rounded:
                messages.error(request, "Start time cannot be in the past.")
                return redirect('user_dashboard')

            if end_rounded <= start_rounded:
                messages.error(request, "End time must be after the start time.")
                return redirect('user_dashboard')

            # ✅ Overlapping booking check
            overlapping = Booking.objects.filter(
                slot=slot,
                status='active',
                start_time__lt=booking.end_time,
                end_time__gt=booking.start_time
            )
            if overlapping.exists():
                messages.error(request, f'Slot {slot.slot_number} is already booked for that time.')
                return redirect('user_dashboard')

            # ✅ Save booking
            booking.user = request.user
            booking.status = 'active'
            booking.save()

            slot.status = 'booked'
            slot.save()

            messages.success(request, f'Slot {slot.slot_number} booked successfully!')
            return redirect('user_dashboard')
        else:
            messages.error(request, 'Invalid booking details. Please check again.')
    else:
        form = BookingForm(initial={'slot': slot})

    return render(request, 'book_slot.html', {'form': form, 'slot': slot})


# ---------------------------
# Cancel Booking (User)
# ---------------------------
@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id, user=request.user)
    if booking.status == 'active':
        booking.status = 'cancelled'
        booking.save()

        # Release slot if no other active bookings exist
        if not Booking.objects.filter(slot=booking.slot, status='active').exists():
            booking.slot.status = 'available'
            booking.slot.save()

        messages.success(request, f'Booking for Slot {booking.slot.slot_number} cancelled.')
    return redirect('user_dashboard')


# ---------------------------
# Admin Dashboard
# ---------------------------
@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    now = timezone.localtime(timezone.now())

    # ✅ Auto-expire old bookings
    expired_bookings = Booking.objects.filter(status='active', end_time__lt=now)
    for booking in expired_bookings:
        booking.status = 'cancelled'
        booking.save()
        if not Booking.objects.filter(slot=booking.slot, status='active').exists():
            booking.slot.status = 'available'
            booking.slot.save()

    slots = ParkingSlot.objects.all().order_by('slot_number')
    bookings = Booking.objects.all().order_by('-created_at')
    users = User.objects.all().order_by('username')

    return render(request, 'admin_dashboard.html', {
        'slots': slots,
        'bookings': bookings,
        'users': users,
    })


# ---------------------------
# Add Slot (Admin)
# ---------------------------
@login_required
@user_passes_test(is_admin)
def slot_add(request):
    if request.method == 'POST':
        form = ParkingSlotForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'New parking slot added successfully.')
            return redirect('admin_dashboard')
        else:
            messages.error(request, 'Please fix the form errors.')
    else:
        form = ParkingSlotForm()
    return render(request, 'slot_form.html', {'form': form, 'title': 'Add Slot'})


# ---------------------------
# Edit Slot (Admin)
# ---------------------------
@login_required
@user_passes_test(is_admin)
def slot_edit(request, slot_id):
    slot = get_object_or_404(ParkingSlot, pk=slot_id)
    if request.method == 'POST':
        form = ParkingSlotForm(request.POST, instance=slot)
        if form.is_valid():
            form.save()
            messages.success(request, f'Slot {slot.slot_number} updated successfully.')
            return redirect('admin_dashboard')
    else:
        form = ParkingSlotForm(instance=slot)
    return render(request, 'slot_form.html', {'form': form, 'title': 'Edit Slot'})


# ---------------------------
# Delete Slot (Admin)
# ---------------------------
@login_required
@user_passes_test(is_admin)
def slot_delete(request, slot_id):
    slot = get_object_or_404(ParkingSlot, pk=slot_id)
    slot.delete()
    messages.success(request, f'Slot {slot.slot_number} deleted successfully.')
    return redirect('admin_dashboard')


# ---------------------------
# Cancel Booking (Admin)
# ---------------------------
@login_required
@user_passes_test(is_admin)
def booking_cancel_admin(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id)
    booking.status = 'cancelled'
    booking.save()

    if not Booking.objects.filter(slot=booking.slot, status='active').exists():
        booking.slot.status = 'available'
        booking.slot.save()

    messages.success(request, f'Booking for Slot {booking.slot.slot_number} cancelled by admin.')
    return redirect('admin_dashboard')
