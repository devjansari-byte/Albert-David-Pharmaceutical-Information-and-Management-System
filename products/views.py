from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from .models import PharmaceuticalProduct


def product_list(request):
    """Display active pharmaceutical products with keyword and category filtering."""
    query = request.GET.get("q", "").strip()
    category = request.GET.get("category", "").strip()

    products = PharmaceuticalProduct.objects.filter(is_active=True)
    if query:
        products = products.filter(
            Q(name__icontains=query)
            | Q(generic_name__icontains=query)
            | Q(sku_code__icontains=query)
        )
    if category:
        products = products.filter(category=category)

    return render(
        request,
        "products/product_list.html",
        {
            "products": products,
            "categories": PharmaceuticalProduct.CATEGORY_CHOICES,
            "selected_category": category,
            "search_query": query,
        },
    )


def product_detail(request, slug):
    """Display full formulation details for an active pharmaceutical product."""
    product = get_object_or_404(PharmaceuticalProduct, slug=slug, is_active=True)
    return render(request, "products/product_detail.html", {"product": product})
