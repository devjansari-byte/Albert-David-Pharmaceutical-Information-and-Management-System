from django.test import TestCase
from django.urls import reverse

from products.models import PharmaceuticalProduct
from .models import Enquiry


class EnquiriesFlowTests(TestCase):
    """Tests for enquiry form validation and successful ORM persistence."""

    def setUp(self):
        self.product = PharmaceuticalProduct.objects.create(
            sku_code="ENQ-01",
            name="Cefodav 1g",
            dosage_form="Injection",
            strength="1 g",
            description="Hospital injectable.",
        )

    def test_valid_enquiry_creates_record_and_redirects(self):
        resp = self.client.post(
            reverse("enquiries:create"),
            {
                "full_name": "Dr. Kavita Rao",
                "email": "kavita@hospital.example",
                "phone": "+91 98765 43210",
                "organization": "City Care Hospital",
                "enquiry_type": Enquiry.TYPE_PRODUCT,
                "product": self.product.pk,
                "message": "Requesting batch COA and hospital supply quotation for 500 units.",
            },
        )
        self.assertRedirects(resp, reverse("enquiries:submitted"))
        self.assertEqual(Enquiry.objects.count(), 1)
        saved = Enquiry.objects.first()
        self.assertEqual(saved.product, self.product)
        self.assertEqual(saved.status, Enquiry.STATUS_NEW)

    def test_invalid_enquiry_inputs_rejected(self):
        resp = self.client.post(
            reverse("enquiries:create"),
            {
                "full_name": "A",
                "email": "not-an-email",
                "phone": "123",
                "enquiry_type": Enquiry.TYPE_SERVICE,
                "message": "Too short",
            },
        )
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(Enquiry.objects.count(), 0)
        form = resp.context["form"]
        self.assertIn("full_name", form.errors)
        self.assertIn("email", form.errors)
        self.assertIn("phone", form.errors)
        self.assertIn("message", form.errors)
