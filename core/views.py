from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Doctor, Medicine, MedicineOrder


def home(request):
    return render(
        request,
        'core/home.html'
    )


def dashboard(request):
    doctors = Doctor.objects.filter(
        available=True
    )

    medicines = Medicine.objects.filter(
        available=True
    )

    context = {
        'doctor_count': doctors.count(),
        'medicine_count': medicines.count(),
        'doctors': doctors[:5],
        'medicines': medicines[:5],
    }

    return render(
        request,
        'core/dashboard.html',
        context
    )


def doctor_list(request):
    doctors = Doctor.objects.filter(
        available=True
    )

    return render(
        request,
        'core/doctor_list.html',
        {
            'doctors': doctors
        }
    )


def medicine_list(request):
    medicines = Medicine.objects.filter(
        available=True
    )

    return render(
        request,
        'core/medicine_list.html',
        {
            'medicines': medicines
        }
    )


@login_required(login_url='login')
def book_appointment(request, doctor_id):
    doctor = get_object_or_404(
        Doctor,
        id=doctor_id,
        available=True
    )

    # Temporary response until appointment model/page is added
    return render(
        request,
        'core/book_appointment.html',
        {
            'doctor': doctor
        }
    )


@login_required(login_url='login')
def order_medicine(request, medicine_id):

    medicine = get_object_or_404(
        Medicine,
        id=medicine_id,
        available=True
    )

    error = None

    if request.method == 'POST':

        try:
            quantity = int(
                request.POST.get('quantity', 1)
            )

        except (ValueError, TypeError):
            quantity = 0

        if quantity <= 0:

            error = 'Please enter a valid quantity.'

        elif quantity > medicine.stock:

            error = f'Only {medicine.stock} units are available.'

        else:

            MedicineOrder.objects.create(
                user=request.user,
                medicine=medicine,
                quantity=quantity
            )

            medicine.stock -= quantity
            medicine.save()

            return redirect(
                'core:medicine_list'
            )

    return render(
        request,
        'core/order_medicine.html',
        {
            'medicine': medicine,
            'error': error
        }
    )


@login_required(login_url='login')
def my_orders(request):
    orders = MedicineOrder.objects.filter(
        user=request.user
    ).select_related('medicine').order_by('-order_date')

    return render(
        request,
        'core/my_orders.html',
        {
            'orders': orders
        }
    )