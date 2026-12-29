from datetime import date
from pathlib import Path

from django.apps import apps
from django.conf import settings
from django.test import Client, TestCase
from django.urls import reverse

from distributors.models import Distributor
from enquiries.models import Enquiry
from products.models import PharmaceuticalProduct
from services.models import ServiceOffering
from .models import CompanyActivity


class CoreSetupAndPagesTests(TestCase):
    """Tests for Week 1/2 setup, public company pages, navigation, and responsive layout."""

    def setUp(self):
        self.product = PharmaceuticalProduct.objects.create(
            sku_code="CORE-01",
            name="CoreTest Tablet",
            dosage_form="Tablet",
            strength="250 mg",
            description="Sample formulation for homepage rendering test.",
        )
        self.service = ServiceOffering.objects.create(
            title="CoreTest QA",
            category=ServiceOffering.CATEGORY_QUALITY,
            summary="Analytical testing",
            details="Full QC testing suite.",
            is_featured=True,
        )
        self.distributor = Distributor.objects.create(
            company_name="CoreTest Dist",
            contact_person="Ravi",
            email="ravi@example.com",
            phone="9876543210",
            region="South",
            city="Chennai",
            license_number="DL-TN-1001",
            status=Distributor.STATUS_APPROVED,
        )
        self.published_activity = CompanyActivity.objects.create(
            title="Community Respiratory Camp",
            activity_type=CompanyActivity.TYPE_COMMUNITY,
            event_date=date(2026, 11, 15),
            location="Kolkata",
            summary="Public screening and clinical outreach program.",
            details="Full event summary.",
            is_published=True,
        )
        self.draft_activity = CompanyActivity.objects.create(
            title="Internal Draft Update",
            activity_type=CompanyActivity.TYPE_CORPORATE,
            event_date=date(2026, 12, 1),
            location="HQ",
            summary="Unpublished internal draft.",
            details="Should stay hidden from public views.",
            is_published=False,
        )

    def test_all_seven_focused_apps_registered(self):
        installed = {cfg.name for cfg in apps.get_app_configs()}
        expected = {
            "core",
            "products",
            "services",
            "enquiries",
            "distributors",
            "customers",
            "administration",
        }
        self.assertTrue(expected.issubset(installed))

    def test_public_company_pages_inherit_layout_and_link_products_and_enquiries(self):
        pages = [
            ("core:home", "CoreTest Tablet"),
            ("core:about", "About Albert David"),
            ("core:healthcare_services", "CoreTest QA"),
            ("core:activities", "Community Respiratory Camp"),
            ("core:contact", "Contact Albert David PIMS"),
            ("core:sitemap", "Requirements"),
            ("core:kickoff", "Weekly Review Schedule"),
            ("core:ui_ux", "geY6YQdnRFcjHQBWnJMal1"),
        ]
        products_url = reverse("products:list")
        enquiries_url = reverse("enquiries:create")

        for route_name, expected_text in pages:
            resp = self.client.get(reverse(route_name))
            self.assertEqual(resp.status_code, 200, f"Failed route: {route_name}")
            self.assertContains(resp, expected_text)
            self.assertContains(resp, 'name="viewport"')
            self.assertContains(resp, 'id="mobile-menu-toggle"')
            self.assertContains(resp, products_url)
            self.assertContains(resp, enquiries_url)

    def test_activities_filtering_and_unpublished_visibility_control(self):
        list_resp = self.client.get(reverse("core:activities"), {"type": CompanyActivity.TYPE_COMMUNITY})
        self.assertEqual(list_resp.status_code, 200)
        self.assertContains(list_resp, "Community Respiratory Camp")
        self.assertNotContains(list_resp, "Internal Draft Update")

        ok_detail = self.client.get(reverse("core:activity_detail", args=[self.published_activity.slug]))
        self.assertEqual(ok_detail.status_code, 200)

        draft_detail = self.client.get(reverse("core:activity_detail", args=[self.draft_activity.slug]))
        self.assertEqual(draft_detail.status_code, 404)

    def test_contact_page_submission_validation_and_csrf(self):
        bad_resp = self.client.post(
            reverse("core:contact"),
            {
                "full_name": "X",
                "email": "invalid",
                "phone": "12",
                "enquiry_type": Enquiry.TYPE_PRODUCT,
                "message": "short",
            },
        )
        self.assertEqual(bad_resp.status_code, 200)
        self.assertEqual(Enquiry.objects.count(), 0)
        self.assertIn("email", bad_resp.context["form"].errors)
        self.assertIn("phone", bad_resp.context["form"].errors)
        self.assertIn("message", bad_resp.context["form"].errors)

        ok_resp = self.client.post(
            reverse("core:contact"),
            {
                "full_name": "Dr. Arindam Bose",
                "email": "arindam@clinic.example",
                "phone": "+91 98300 11223",
                "organization": "Parkview Clinic",
                "enquiry_type": Enquiry.TYPE_SERVICE,
                "message": "Requesting details on WHO-GMP analytical testing turnaround.",
            },
        )
        self.assertRedirects(ok_resp, reverse("core:contact"))
        self.assertEqual(Enquiry.objects.count(), 1)

        csrf_client = Client(enforce_csrf_checks=True)
        csrf_resp = csrf_client.post(reverse("core:contact"), {"full_name": "No CSRF"})
        self.assertEqual(csrf_resp.status_code, 403)

    def test_public_navigation_routes_and_static_assets_exist(self):
        public_routes = [
            "core:home",
            "core:about",
            "core:healthcare_services",
            "core:activities",
            "core:contact",
            "core:sitemap",
            "core:kickoff",
            "core:ui_ux",
            "products:list",
            "services:list",
            "enquiries:create",
            "distributors:list",
            "distributors:apply",
            "customers:login",
            "customers:register",
        ]
        for route_name in public_routes:
            resp = self.client.get(reverse(route_name))
            self.assertEqual(resp.status_code, 200, f"Route failed: {route_name}")

        css_path = Path(settings.BASE_DIR) / "static" / "css" / "main.css"
        js_path = Path(settings.BASE_DIR) / "static" / "js" / "main.js"
        favicon_path = Path(settings.BASE_DIR) / "static" / "img" / "favicon.svg"
        self.assertTrue(css_path.is_file())
        self.assertTrue(js_path.is_file())
        self.assertTrue(favicon_path.is_file())
        css_text = css_path.read_text(encoding="utf-8")
        self.assertIn("@media (max-width: 1040px)", css_text)
        self.assertIn("@media (max-width: 960px)", css_text)
        self.assertIn("@media (max-width: 600px)", css_text)
