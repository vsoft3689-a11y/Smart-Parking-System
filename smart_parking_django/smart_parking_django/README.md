Smart Parking System (Django)
=============================

This is a  production-style Django project implementing the Smart Parking System.
It includes:
 - Custom User model with vehicle_number and role (user/admin)
 - ParkingSlot model
 - Booking model
 - Register/Login/Logout
 - User dashboard (view slots, book, cancel, history)
 - Admin dashboard (manage slots, view bookings, manage users)
 - Bootstrap-based responsive templates

How to run (local):
1. Create and activate a Python 3.8+ virtualenv
   python -m venv venv
   source venv/bin/activate   (Linux/macOS) or venv\Scripts\activate (Windows)

2. Install dependencies
   pip install -r requirements.txt

3. Run migrations
   python manage.py migrate

4. Create superuser (for admin)
   python manage.py createsuperuser

5. Run development server
   python manage.py runserver

6. Open http://127.0.0.1:8000/ in browser

Notes:
 - This project uses SQLite (default Django DB) and stores DB in db.sqlite3 at project root.
 - Admin site is available at /admin/ (use superuser credentials).
 -  user registration and authentication are implemented.
