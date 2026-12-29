from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect, render

from enquiries.models import Enquiry
from .forms import CustomerProfileForm, CustomerRegistrationForm
from .models import CustomerProfile


class CustomerLoginView(LoginView):
    """Customer sign-in view redirecting already authenticated users."""

    template_name = "customers/login.html"
    redirect_authenticated_user = True


class CustomerLogoutView(LogoutView):
    """Standard POST logout view redirecting to homepage."""

    next_page = "core:home"


def register(request):
    """Register a new customer account and associated profile."""
    if request.user.is_authenticated:
        return redirect("customers:portal")

    if request.method == "POST":
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Welcome to AlbertDavidPIMS. Your customer account is ready.")
            return redirect("customers:portal")
    else:
        form = CustomerRegistrationForm()

    return render(request, "customers/register.html", {"form": form})


@login_required
def portal(request):
    """Authenticated customer dashboard showing profile management and recent enquiries."""
    profile, _ = CustomerProfile.objects.get_or_create(
        user=request.user,
        defaults={"phone": "0000000"},
    )

    if request.method == "POST":
        form = CustomerProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Your customer profile has been updated.")
            return redirect("customers:portal")
    else:
        form = CustomerProfileForm(instance=profile)

    user_enquiries = (
        Enquiry.objects.filter(email__iexact=request.user.email)
        if request.user.email
        else Enquiry.objects.none()
    )

    return render(
        request,
        "customers/portal.html",
        {
            "profile": profile,
            "form": form,
            "enquiries": user_enquiries,
        },
    )
