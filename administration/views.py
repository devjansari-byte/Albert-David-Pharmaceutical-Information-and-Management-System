from functools import wraps

from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from distributors.models import Distributor
from enquiries.models import Enquiry
from products.forms import ProductForm
from products.models import PharmaceuticalProduct
from services.models import ServiceOffering
from .forms import DistributorStatusForm, EnquiryStatusForm

User = get_user_model()


def staff_required(view_func):
    """Require authentication and staff status, returning HTTP 403 for non-staff users."""

    @login_required
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if not request.user.is_staff:
            raise PermissionDenied("Staff privileges are required to access PIMS Administration.")
        return view_func(request, *args, **kwargs)

    return _wrapped


def _update_record_status(request, pk, model_cls, form_cls, label):
    """Shared helper to validate and persist status updates on enquiries/distributors."""
    instance = get_object_or_404(model_cls, pk=pk)
    form = form_cls(request.POST, instance=instance)
    if form.is_valid():
        form.save()
        messages.success(request, f"{label} status updated.")
    else:
        messages.error(request, f"Invalid status selected for {label.lower()}.")
    return redirect("administration:dashboard")


@staff_required
def dashboard(request):
    """Internal staff administration dashboard for AlbertDavidPIMS."""
    context = {
        "metrics": {
            "products": PharmaceuticalProduct.objects.count(),
            "services": ServiceOffering.objects.count(),
            "enquiries": Enquiry.objects.count(),
            "pending_enquiries": Enquiry.objects.filter(status=Enquiry.STATUS_NEW).count(),
            "distributors": Distributor.objects.count(),
            "pending_distributors": Distributor.objects.filter(status=Distributor.STATUS_PENDING).count(),
            "customers": User.objects.filter(is_staff=False).count(),
        },
        "enquiries": Enquiry.objects.select_related("product")[:15],
        "distributors": Distributor.objects.all()[:15],
        "products": PharmaceuticalProduct.objects.all()[:12],
        "product_form": ProductForm(),
        "enquiry_statuses": Enquiry.STATUS_CHOICES,
        "distributor_statuses": Distributor.STATUS_CHOICES,
    }
    return render(request, "administration/dashboard.html", context)


@staff_required
@require_POST
def update_enquiry_status(request, pk):
    return _update_record_status(request, pk, Enquiry, EnquiryStatusForm, "Enquiry")


@staff_required
@require_POST
def update_distributor_status(request, pk):
    return _update_record_status(request, pk, Distributor, DistributorStatusForm, "Distributor")


@staff_required
@require_POST
def create_product(request):
    """Allow staff to add a pharmaceutical product with optional media image upload."""
    form = ProductForm(request.POST, request.FILES)
    if form.is_valid():
        product = form.save()
        messages.success(request, f"Product '{product.name}' created.")
    else:
        first_err = next(iter(form.errors.values()))[0]
        messages.error(request, f"Could not create product: {first_err}")
    return redirect("administration:dashboard")
