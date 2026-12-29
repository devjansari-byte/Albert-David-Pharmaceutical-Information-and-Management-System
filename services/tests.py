from django.test import TestCase
from django.urls import reverse

from .models import ServiceOffering


class ServicesViewsTests(TestCase):
    """Tests for services listing, category filtering, and inactive isolation."""

    def setUp(self):
        self.active_srv = ServiceOffering.objects.create(
            title="Sterile Manufacturing",
            category=ServiceOffering.CATEGORY_MANUFACTURING,
            summary="Aseptic vial lines.",
            details="Full GMP sterile production.",
            is_active=True,
        )
        self.hidden_srv = ServiceOffering.objects.create(
            title="Internal Legacy Service",
            category=ServiceOffering.CATEGORY_QUALITY,
            summary="Deprecated.",
            details="Not public.",
            is_active=False,
        )

    def test_service_list_and_detail(self):
        resp = self.client.get(reverse("services:list"), {"category": "manufacturing"})
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Sterile Manufacturing")
        self.assertNotContains(resp, "Internal Legacy Service")

        detail_resp = self.client.get(reverse("services:detail", args=[self.active_srv.slug]))
        self.assertEqual(detail_resp.status_code, 200)

        hidden_resp = self.client.get(reverse("services:detail", args=[self.hidden_srv.slug]))
        self.assertEqual(hidden_resp.status_code, 404)
