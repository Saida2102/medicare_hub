from django.urls import path
from . import views

app_name = "core"

urlpatterns = [
    path(
        "",
        views.home,
        name="home"
    ),

    path(
        "dashboard/",
        views.dashboard,
        name="dashboard"
    ),

    path(
        "medicines/",
        views.medicine_list,
        name="medicine_list"
    ),

    path(
        "medicines/<int:medicine_id>/order/",
        views.order_medicine,
        name="order_medicine"
    ),

    path(
        "my-orders/",
        views.my_orders,
        name="my_orders"
    ),

    path(
        "doctors/",
        views.doctor_list,
        name="doctor_list"
    ),

    path(
        "doctors/<int:doctor_id>/book/",
        views.book_appointment,
        name="book_appointment"
    ),
]

