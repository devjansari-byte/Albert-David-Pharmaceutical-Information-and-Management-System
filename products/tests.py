from django.test import TestCase
from django.urls import reverse

from .models import PharmaceuticalProduct


class ProductsViewsTests(TestCase):
    """Tests for product listing, filtering, detail routing, and active-only access."""

    def setUp(self):
        self.active_tab = PharmaceuticalProduct.objects.create(
            sku_code="ad-t1",
            name="Albevit Plus",
            generic_name="Paracetamol",
            category=PharmaceuticalProduct.CATEGORY_TABLETS,
            dosage_form="Tablet",
            strength="650 mg",
            description="Oral tablet.",
            is_active=True,
        )
        self.inactive_inj = PharmaceuticalProduct.objects.create(
            sku_code="ad-i2",
            name="Archived Vial",
            generic_name="Cefotaxime",
            category=PharmaceuticalProduct.CATEGORY_INJECTABLES,
            dosage_form="Injection",
            strength="1 g",
            description="Retired product.",
            is_active=False,
        )

    def test_sku_normalized_and_active_filtering(self):
        self.assertEqual(self.active_tab.sku_code, "AD-T1")
        resp = self.client.get(reverse("products:list"))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Albevit Plus")
        self.assertNotContains(resp, "Archived Vial")

        search_resp = self.client.get(reverse("products:list"), {"q": "AD-T1", "category": "tablets"})
        self.assertEqual(search_resp.status_code, 200)
        self.assertContains(search_resp, "Albevit Plus")

    def test_inactive_product_detail_returns_404(self):
        ok_resp = self.client.get(reverse("products:detail", args=[self.active_tab.slug]))
        self.assertEqual(ok_resp.status_code, 200)

        hidden_resp = self.client.get(reverse("products:detail", args=[self.inactive_inj.slug]))
        self.assertEqual(hidden_resp.status_code, 404)
