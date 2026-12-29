from django.urls import path

from . import views

app_name = "administration"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("enquiries/<int:pk>/status/", views.update_enquiry_status, name="update_enquiry_status"),
    path("distributors/<int:pk>/status/", views.update_distributor_status, name="update_distributor_status"),
    path("products/create/", views.create_product, name="create_product"),
]
