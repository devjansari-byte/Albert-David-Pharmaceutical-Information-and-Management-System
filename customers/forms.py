from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.db import transaction

from core.validators import normalize_phone_and_validate
from .models import CustomerProfile

User = get_user_model()


class CustomerRegistrationForm(UserCreationForm):
    """Creates a Django User alongside an AlbertDavidPIMS CustomerProfile."""

    first_name = forms.CharField(max_length=80, required=True)
    last_name = forms.CharField(max_length=80, required=True)
    email = forms.EmailField(required=True)
    organization_name = forms.CharField(max_length=160, required=False)
    phone = forms.CharField(max_length=24, required=True)
    city = forms.CharField(max_length=80, required=False)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "first_name", "last_name", "email")

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email address already exists.")
        return email

    def clean_phone(self):
        return normalize_phone_and_validate(self.cleaned_data.get("phone", ""))

    @transaction.atomic
    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data["first_name"].strip()
        user.last_name = self.cleaned_data["last_name"].strip()
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
            CustomerProfile.objects.create(
                user=user,
                organization_name=self.cleaned_data.get("organization_name", "").strip(),
                phone=self.cleaned_data["phone"],
                city=self.cleaned_data.get("city", "").strip(),
            )
        return user


class CustomerProfileForm(forms.ModelForm):
    """Allows authenticated customers to update their organization profile."""

    class Meta:
        model = CustomerProfile
        fields = ["organization_name", "phone", "city", "address"]
        widgets = {
            "address": forms.Textarea(attrs={"rows": 3}),
        }

    def clean_phone(self):
        return normalize_phone_and_validate(self.cleaned_data.get("phone", ""))
