from django import forms
from django.contrib.auth.models import User

from accounts.models import (
    PatientProfile,
    Prescription,
    MedicineReminder,
    SymptomCheck,
    ContactMessage,
)

from core.models import Appointment


# ============================================================
# REGISTER FORM
# ============================================================

class RegisterForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Enter password'
            }
        )
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Confirm password'
            }
        )
    )

    class Meta:
        model = User

        fields = [
            'username',
            'email',
            'password'
        ]

        widgets = {
            'username': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter username'
                }
            ),

            'email': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter email'
                }
            ),
        }

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if (
            password
            and confirm_password
            and password != confirm_password
        ):
            self.add_error(
                'confirm_password',
                'Passwords do not match'
            )

        return cleaned_data


# ============================================================
# PATIENT PROFILE FORM
# ============================================================

class PatientProfileForm(forms.ModelForm):

    class Meta:
        model = PatientProfile

        fields = [
            'full_name',
            'age',
            'gender',
            'phone',
            'address',
            'medical_history'
        ]

        widgets = {
            'full_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter full name'
                }
            ),

            'age': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter age'
                }
            ),

            'gender': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),

            'phone': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter phone number'
                }
            ),

            'address': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 3,
                    'placeholder': 'Enter address'
                }
            ),

            'medical_history': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'placeholder': 'Enter medical history'
                }
            ),
        }


# ============================================================
# APPOINTMENT FORM
# ============================================================

class AppointmentForm(forms.ModelForm):

    class Meta:
        model = Appointment

        fields = [
            'doctor',
            'appointment_date',
            'appointment_time',
        ]

        widgets = {
            'doctor': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),

            'appointment_date': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': 'form-control'
                }
            ),

            'appointment_time': forms.TimeInput(
                attrs={
                    'type': 'time',
                    'class': 'form-control'
                }
            ),
        }


# ============================================================
# PRESCRIPTION FORM
# ============================================================

class PrescriptionForm(forms.ModelForm):

    class Meta:
        model = Prescription

        fields = [
            'doctor_name',
            'prescription_file',
            'notes'
        ]

        widgets = {
            'doctor_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter doctor name'
                }
            ),

            'prescription_file': forms.ClearableFileInput(
                attrs={
                    'class': 'form-control'
                }
            ),

            'notes': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'placeholder': 'Enter notes'
                }
            ),
        }


# ============================================================
# MEDICINE REMINDER FORM
# ============================================================

class MedicineReminderForm(forms.ModelForm):

    class Meta:
        model = MedicineReminder

        fields = [
            'medicine_name',
            'dosage',
            'reminder_date',
            'reminder_time',
            'status'
        ]

        widgets = {
            'medicine_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter medicine name'
                }
            ),

            'dosage': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Example: 500mg'
                }
            ),

            'reminder_date': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': 'form-control'
                }
            ),

            'reminder_time': forms.TimeInput(
                attrs={
                    'type': 'time',
                    'class': 'form-control'
                }
            ),

            'status': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),
        }


# ============================================================
# SYMPTOM CHECKER FORM
# ============================================================

class SymptomCheckForm(forms.ModelForm):

    class Meta:
        model = SymptomCheck

        fields = [
            'symptoms'
        ]

        widgets = {
            'symptoms': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 5,
                    'placeholder': 'Enter your symptoms...'
                }
            ),
        }


# ============================================================
# CONTACT MESSAGE FORM
# ============================================================

class ContactMessageForm(forms.ModelForm):

    class Meta:
        model = ContactMessage

        fields = [
            'name',
            'email',
            'subject',
            'message'
        ]

        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter your name'
                }
            ),

            'email': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter your email'
                }
            ),

            'subject': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter subject'
                }
            ),

            'message': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 5,
                    'placeholder': 'Enter your message...'
                }
            ),
        }

