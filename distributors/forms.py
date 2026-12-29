from django import forms

from core.validators import normalize_phone_and_validate, validate_trimmed_min_length
from .models import Distributor


class DistributorApplicationForm(forms.ModelForm):
    """Onboarding form for prospective pharmaceutical distributors."""

    class Meta:
        model = Distributor
        fields = [
            "company_name",
            "contact_person",
            "email",
            "phone",
            "region",
            "city",
            "license_number",
        ]

    def clean_company_name(self):
        return validate_trimmed_min_length(self.cleaned_data.get("company_name", ""), 2, "Company name")

    def clean_contact_person(self):
        return validate_trimmed_min_length(self.cleaned_data.get("contact_person", ""), 2, "Contact person")

    def clean_phone(self):
        return normalize_phone_and_validate(self.cleaned_data.get("phone", ""))

    def clean_license_number(self):
        license_no = validate_trimmed_min_length(
            self.cleaned_data.get("license_number", ""), 5, "Drug license number"
        ).upper()
        if Distributor.objects.filter(license_number=license_no).exists():
            raise forms.ValidationError("A distributor with this license number is already registered.")
        return license_no
