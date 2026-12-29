from django.urls import path

from . import views

app_name = "customers"

urlpatterns = [
    path("register/", views.register, name="register"),
    path("login/", views.CustomerLoginView.as_view(), name="login"),
    path("logout/", views.CustomerLogoutView.as_view(), name="logout"),
    path("portal/", views.portal, name="portal"),
]
