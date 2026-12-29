from django.shortcuts import get_object_or_404, render

from .models import ServiceOffering


def service_list(request):
    """Display active pharmaceutical services with optional category filtering."""
    category = request.GET.get("category", "").strip()
    services = ServiceOffering.objects.filter(is_active=True)
    if category:
        services = services.filter(category=category)

    return render(
        request,
        "services/service_list.html",
        {
            "services": services,
            "categories": ServiceOffering.CATEGORY_CHOICES,
            "selected_category": category,
        },
    )


def service_detail(request, slug):
    """Display detailed information for a specific pharmaceutical service."""
    service = get_object_or_404(ServiceOffering, slug=slug, is_active=True)
    return render(request, "services/service_detail.html", {"service": service})
