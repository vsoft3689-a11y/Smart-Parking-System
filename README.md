# Smart Parking System

## 📌 Overview

The purpose of the **Smart Parking System** is to provide a web-based application that helps users find and book available parking slots efficiently. It aims to eliminate the need for manual searching, reduce parking congestion, and optimize parking space usage.
The system will have two main interfaces: one for Users (for booking slots) and one for Admins (for managing slots and monitoring bookings).


## 🚀 Features

    -   Allow users to register, log in, and book parking slots online.
    -   Show real-time slot availability.
    -   Enable users to view and cancel their bookings.
    -   Provide an admin dashboard to manage slots, users, and bookings.
    -   Store data securely in a SQLite database.
    -   Have a responsive, modern UI using Bootstrap.
## 🛠️ Technologies Used

- **Frontend:** HTML, CSS, JavaScript,bootstrap
- **Backend:** Python,Django
- **Database:** SQLite
- **Tools:**  VS Code, Git, Python 3.x

## 🔧 Installation & Setup

### Prerequisites

- Python 3.x  or later
- SQLite Database
- Any IDE (Pycharm, VS Code)

### Steps to Set Up Locally

1. Clone the repository:

   ```bash
   git clone https://github.com/vsoft3689-a11y/Smart-Parking-System.git
   ```

2. Navigate to the project folder:

   ```bash
   cd Smart-Parking-System
   ```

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


