from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from enquiries.models import Enquiry
from .models import CustomerProfile

User = get_user_model()


class CustomersPortalAndAuthTests(TestCase):
    """Tests for customer registration, login access controls, and profile updates."""

    def test_portal_requires_authentication(self):
        resp = self.client.get(reverse("customers:portal"))
        self.assertRedirects(resp, f"{reverse('customers:login')}?next={reverse('customers:portal')}")

    def test_registration_creates_profile_and_allows_portal_update(self):
        reg_resp = self.client.post(
            reverse("customers:register"),
            {
                "username": "buyer_clinic",
                "first_name": "Priya",
                "last_name": "Menon",
                "email": "priya@clinic.example",
                "organization_name": "Menon Clinic",
                "phone": "9845012345",
                "city": "Kochi",
                "password1": "StrongPass#2026!",
                "password2": "StrongPass#2026!",
            },
        )
        self.assertRedirects(reg_resp, reverse("customers:portal"))
        user = User.objects.get(username="buyer_clinic")
        self.assertTrue(CustomerProfile.objects.filter(user=user, organization_name="Menon Clinic").exists())

        Enquiry.objects.create(
            full_name="Priya Menon",
            email="priya@clinic.example",
            phone="9845012345",
            message="Checking delivery lead times for Kochi clinic order.",
        )

        portal_resp = self.client.get(reverse("customers:portal"))
        self.assertEqual(portal_resp.status_code, 200)
        self.assertContains(portal_resp, "Product Information")

        bad_update = self.client.post(
            reverse("customers:portal"),
            {"organization_name": "Menon Clinic", "phone": "12", "city": "Kochi", "address": ""},
        )
        self.assertEqual(bad_update.status_code, 200)
        self.assertIn("phone", bad_update.context["form"].errors)
