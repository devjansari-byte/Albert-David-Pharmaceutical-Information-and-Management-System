from django.shortcuts import redirect, render

from .forms import handle_enquiry_form


def enquiry_create(request):
    """Handle product, service, quality, or distribution enquiry submissions."""
    form, saved = handle_enquiry_form(request)
    if saved:
        return redirect("enquiries:submitted")
    return render(request, "enquiries/enquiry_form.html", {"form": form})


def enquiry_submitted(request):
    """Render confirmation page after a valid enquiry submission."""
    return render(request, "enquiries/enquiry_submitted.html")
