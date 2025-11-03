from django.urls import path
from . import views

urlpatterns = [
    # ---------------------------
    # Public pages
    # ---------------------------
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # ---------------------------
    # User Dashboard & Bookings
    # ---------------------------
    path('dashboard/', views.user_dashboard, name='user_dashboard'),
    path('book/', views.book_slot, name='book_slot'),  # optional form without selecting slot
    path('book/<int:slot_id>/', views.book_slot, name='book_slot_with_id'),
    path('cancel/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),

    # ---------------------------
    # Admin Dashboard & Management
    # ---------------------------
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/slot/add/', views.slot_add, name='slot_add'),
    path('admin/slot/edit/<int:slot_id>/', views.slot_edit, name='slot_edit'),
    path('admin/slot/delete/<int:slot_id>/', views.slot_delete, name='slot_delete'),
    path('admin/booking/cancel/<int:booking_id>/', views.booking_cancel_admin, name='booking_cancel_admin'),
]
