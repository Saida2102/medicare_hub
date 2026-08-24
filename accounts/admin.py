from django.contrib import admin
from .models import (
PatientProfile,
Prescription,
MedicineReminder,
SymptomCheck,
ContactMessage,
)

admin.site.register(PatientProfile)
admin.site.register(Prescription)
admin.site.register(MedicineReminder)
admin.site.register(SymptomCheck)
admin.site.register(ContactMessage)
