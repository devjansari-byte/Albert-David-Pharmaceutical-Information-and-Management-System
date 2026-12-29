from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import DistributorApplicationForm
from .models import Distributor


def distributor_list(request):
    """Display approved distributors with optional region filtering."""
    region = request.GET.get("region", "").strip()
    distributors = Distributor.objects.filter(status=Distributor.STATUS_APPROVED)
    regions = (
        Distributor.objects.filter(status=Distributor.STATUS_APPROVED)
        .values_list("region", flat=True)
        .distinct()
        .order_by("region")
    )
    if region:
        distributors = distributors.filter(region__iexact=region)

    return render(
        request,
        "distributors/distributor_list.html",
        {
            "distributors": distributors,
            "regions": regions,
            "selected_region": region,
        },
    )


def distributor_apply(request):
    """Accept new distributor partnership applications (pending admin approval)."""
    if request.method == "POST":
        form = DistributorApplicationForm(request.POST)
        if form.is_valid():
            distributor = form.save(commit=False)
            distributor.status = Distributor.STATUS_PENDING
            distributor.save()
            messages.success(
                request,
                "Application submitted. Our administration team will verify your drug license.",
            )
            return redirect("distributors:list")
    else:
        form = DistributorApplicationForm()

    return render(request, "distributors/distributor_apply.html", {"form": form})
