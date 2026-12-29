from django import forms
from django.contrib import messages

from core.validators import normalize_phone_and_validate, validate_trimmed_min_length
from products.models import PharmaceuticalProduct
from .models import Enquiry


def build_enquiry_initial(request) -> dict:
    """Prefill enquiry form from ?product=<id> and authenticated customer details."""
    initial = {}
    product_id = request.GET.get("product")
    if product_id and product_id.isdigit():
        active_product = PharmaceuticalProduct.objects.filter(pk=int(product_id), is_active=True).first()
        if active_product:
            initial["product"] = active_product

    if request.user.is_authenticated:
        initial["full_name"] = request.user.get_full_name() or request.user.username
        initial["email"] = request.user.email
        profile = getattr(request.user, "customer_profile", None)
        if profile:
            initial["phone"] = profile.phone
            initial["organization"] = profile.organization_name
    return initial


def handle_enquiry_form(request, success_message: str = "Thank you. Your enquiry has been logged for review."):
    """Validate POST submission or return a prefilled EnquiryForm."""
    if request.method == "POST":
        form = EnquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, success_message)
            return form, True
        return form, False
    return EnquiryForm(initial=build_enquiry_initial(request)), False


class EnquiryForm(forms.ModelForm):
    """Public and customer enquiry submission form."""

    class Meta:
        model = Enquiry
        fields = [
            "full_name",
            "email",
            "phone",
            "organization",
            "enquiry_type",
            "product",
            "message",
        ]
        widgets = {
            "message": forms.Textarea(attrs={"rows": 4, "placeholder": "Describe your product, service, or partnership enquiry..."}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["product"].queryset = PharmaceuticalProduct.objects.filter(is_active=True)
        self.fields["product"].empty_label = "General Enquiry (Optional Product)"

    def clean_full_name(self):
        return validate_trimmed_min_length(self.cleaned_data.get("full_name", ""), 2, "Full name")

    def clean_phone(self):
        return normalize_phone_and_validate(self.cleaned_data.get("phone", ""))

    def clean_message(self):
        return validate_trimmed_min_length(self.cleaned_data.get("message", ""), 15, "Message")
