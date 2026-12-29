from django.urls import path

from . import views

app_name = "distributors"

urlpatterns = [
    path("", views.distributor_list, name="list"),
    path("apply/", views.distributor_apply, name="apply"),
]
