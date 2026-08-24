from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from .models import (
    PatientProfile,
    Prescription,
    MedicineReminder,
    SymptomCheck,
    ContactMessage,
)

from core.models import Doctor, Appointment

from .forms import (
    RegisterForm,
    PatientProfileForm,
    AppointmentForm,
    PrescriptionForm,
    MedicineReminderForm,
    SymptomCheckForm,
    ContactMessageForm,
)


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )

            login(request, user)
            return redirect('dashboard')
    else:
        form = RegisterForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


def login_view(request):
    error = ''

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            error = 'Invalid username or password'

    return render(
        request,
        'accounts/login.html',
        {'error': error}
    )


def logout_view(request):
    logout(request)
    return redirect('home')


@login_required(login_url='login')
def dashboard_view(request):
    profile_count = PatientProfile.objects.filter(
        user=request.user
    ).count()

    appointment_count = Appointment.objects.filter(
        user=request.user
    ).count()

    prescription_count = Prescription.objects.filter(
        user=request.user
    ).count()

    reminder_count = MedicineReminder.objects.filter(
        user=request.user
    ).count()

    symptom_count = SymptomCheck.objects.filter(
        user=request.user
    ).count()

    contact_count = ContactMessage.objects.filter(
        user=request.user
    ).count()

    doctor_count = Doctor.objects.count()

    recent_appointments = Appointment.objects.filter(
        user=request.user
    ).order_by(
        '-appointment_date',
        '-appointment_time'
    )[:3]

    recent_reminders = MedicineReminder.objects.filter(
        user=request.user
    ).order_by(
        '-reminder_date',
        '-reminder_time'
    )[:3]

    recent_checks = SymptomCheck.objects.filter(
        user=request.user
    ).order_by('-checked_at')[:3]

    context = {
        'profile_count': profile_count,
        'appointment_count': appointment_count,
        'prescription_count': prescription_count,
        'reminder_count': reminder_count,
        'symptom_count': symptom_count,
        'contact_count': contact_count,
        'recent_appointments': recent_appointments,
        'recent_reminders': recent_reminders,
        'recent_checks': recent_checks,
        'doctor_count': doctor_count,
    }

    return render(
        request,
        'accounts/dashboard.html',
        context
    )


@login_required(login_url='login')
def profile_view(request):
    profile = PatientProfile.objects.filter(
        user=request.user
    ).first()

    return render(
        request,
        'accounts/profile.html',
        {'profile': profile}
    )


@login_required(login_url='login')
def create_profile_view(request):
    if PatientProfile.objects.filter(
        user=request.user
    ).exists():
        return redirect('profile')

    if request.method == 'POST':
        form = PatientProfileForm(request.POST)

        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()

            return redirect('profile')
    else:
        form = PatientProfileForm()

    return render(
        request,
        'accounts/profile_form.html',
        {'form': form}
    )


@login_required(login_url='login')
def update_profile_view(request):
    profile = PatientProfile.objects.filter(
        user=request.user
    ).first()

    if not profile:
        return redirect('create_profile')

    if request.method == 'POST':
        form = PatientProfileForm(
            request.POST,
            instance=profile
        )

        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = PatientProfileForm(
            instance=profile
        )

    return render(
        request,
        'accounts/profile_form.html',
        {'form': form}
    )


@login_required(login_url='login')
def book_appointment_view(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)

        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.user = request.user
            appointment.save()

            return redirect('appointment_list')
    else:
        form = AppointmentForm()

    return render(
        request,
        'accounts/book_appointment.html',
        {'form': form}
    )


@login_required(login_url='login')
def appointment_list_view(request):
    appointments = Appointment.objects.filter(
        user=request.user
    ).order_by(
        '-appointment_date',
        '-appointment_time'
    )

    return render(
        request,
        'accounts/appointment_list.html',
        {'appointments': appointments}
    )


@login_required(login_url='login')
def upload_prescription_view(request):
    if request.method == 'POST':
        form = PrescriptionForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            prescription = form.save(commit=False)
            prescription.user = request.user
            prescription.save()

            return redirect('prescription_list')
    else:
        form = PrescriptionForm()

    return render(
        request,
        'accounts/upload_prescription.html',
        {'form': form}
    )


@login_required(login_url='login')
def prescription_list_view(request):
    prescriptions = Prescription.objects.filter(
        user=request.user
    ).order_by('-uploaded_at')

    return render(
        request,
        'accounts/prescription_list.html',
        {'prescriptions': prescriptions}
    )


@login_required(login_url='login')
def add_reminder_view(request):
    if request.method == 'POST':
        form = MedicineReminderForm(request.POST)

        if form.is_valid():
            reminder = form.save(commit=False)
            reminder.user = request.user
            reminder.save()

            return redirect('reminder_list')
    else:
        form = MedicineReminderForm()

    return render(
        request,
        'accounts/add_reminder.html',
        {'form': form}
    )


@login_required(login_url='login')
def reminder_list_view(request):
    reminders = MedicineReminder.objects.filter(
        user=request.user
    ).order_by(
        'reminder_date',
        'reminder_time'
    )

    return render(
        request,
        'accounts/reminder_list.html',
        {'reminders': reminders}
    )


@login_required(login_url='login')
def doctor_list_view(request):
    search_query = request.GET.get('q', '')

    doctors = Doctor.objects.all()

    if search_query:
        doctors = doctors.filter(
            specialization__icontains=search_query
        )

    context = {
        'doctors': doctors,
        'search_query': search_query,
    }

    return render(
        request,
        'accounts/doctor_list.html',
        context
    )


@login_required(login_url='login')
def symptom_checker_view(request):
    result = None

    if request.method == 'POST':
        form = SymptomCheckForm(request.POST)

        if form.is_valid():
            symptom_text = form.cleaned_data['symptoms'].lower()

            if 'fever' in symptom_text and 'cough' in symptom_text:
                result = (
                    'Possible flu or viral infection. '
                    'Please consult a doctor.'
                )

            elif 'headache' in symptom_text:
                result = (
                    'Could be stress, migraine, or dehydration.'
                )

            elif 'stomach pain' in symptom_text:
                result = (
                    'Could be digestive discomfort. '
                    'Monitor symptoms and consult a doctor if severe.'
                )

            else:
                result = (
                    'Symptoms are unclear. '
                    'Please consult a healthcare professional.'
                )

            SymptomCheck.objects.create(
                user=request.user,
                symptoms=form.cleaned_data['symptoms'],
                result=result
            )
    else:
        form = SymptomCheckForm()

    return render(
        request,
        'accounts/symptom_checker.html',
        {
            'form': form,
            'result': result
        }
    )


def contact_view(request):
    success = False

    if request.method == 'POST':
        form = ContactMessageForm(request.POST)

        if form.is_valid():
            contact = form.save(commit=False)

            if request.user.is_authenticated:
                contact.user = request.user

            contact.save()

            success = True
            form = ContactMessageForm()
    else:
        form = ContactMessageForm()

    return render(
        request,
        'accounts/contact.html',
        {
            'form': form,
            'success': success
        }
    )

