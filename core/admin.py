from django.contrib import admin
from .models import (
    Doctor,
    Medicine,
    MedicineOrder,
    Appointment,
)


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'specialization',
        'qualification',
        'experience',
        'available',
    )


@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'category',
        'price',
        'stock',
        'available',
    )


@admin.register(MedicineOrder)
class MedicineOrderAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'medicine',
        'quantity',
        'order_date',
        'status',
    )


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'doctor',
        'appointment_date',
        'appointment_time',
    )

    search_fields = (
        'user__username',
        'doctor__name',
        'doctor__specialization',
    )

    list_filter = (
        'appointment_date',
        'doctor__specialization',
    )