from django.urls import path
from .views import (
    register_view, login_view, logout_view, dashboard_view,
    profile_view, create_profile_view, update_profile_view,
    book_appointment_view, appointment_list_view,
    upload_prescription_view, prescription_list_view,
    add_reminder_view, reminder_list_view, doctor_list_view,
    symptom_checker_view, contact_view
)

urlpatterns = [
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('dashboard/', dashboard_view, name='dashboard'),

    path('profile/', profile_view, name='profile'),
    path('profile/create/', create_profile_view, name='create_profile'),
    path('profile/update/', update_profile_view, name='update_profile'),

    path('appointments/book/', book_appointment_view, name='book_appointment'),
    path('appointments/', appointment_list_view, name='appointment_list'),

    path('prescriptions/upload/', upload_prescription_view, name='upload_prescription'),
    path('prescriptions/', prescription_list_view, name='prescription_list'),

    path('reminders/add/', add_reminder_view, name='add_reminder'),
    path('reminders/', reminder_list_view, name='reminder_list'),

    path('doctors/', doctor_list_view, name='doctor_list'),

    path('symptom-checker/', symptom_checker_view, name='symptom_checker'),
    path('contact/', contact_view, name='contact'),
]