from django.test import TestCase
from django.urls import reverse

from .models import Distributor


class DistributorsFlowTests(TestCase):
    """Tests for approved-only public visibility and distributor application validation."""

    def setUp(self):
        self.approved = Distributor.objects.create(
            company_name="Approved MedLink",
            contact_person="Suresh Nair",
            email="approved@medlink.example",
            phone="9876543210",
            region="South",
            city="Bengaluru",
            license_number="DL-KA-5501",
            status=Distributor.STATUS_APPROVED,
        )
        self.pending = Distributor.objects.create(
            company_name="Pending Depot",
            contact_person="Rohan",
            email="pending@depot.example",
            phone="9876500000",
            region="North",
            city="Delhi",
            license_number="DL-DL-9901",
            status=Distributor.STATUS_PENDING,
        )

    def test_public_directory_shows_only_approved_distributors(self):
        resp = self.client.get(reverse("distributors:list"))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Approved MedLink")
        self.assertNotContains(resp, "Pending Depot")

    def test_application_forces_pending_status_and_blocks_duplicate_license(self):
        resp = self.client.post(
            reverse("distributors:apply"),
            {
                "company_name": "Metro Health Logistics",
                "contact_person": "Neha Shah",
                "email": "neha@metro.example",
                "phone": "9820098200",
                "region": "West",
                "city": "Pune",
                "license_number": "dl-mh-7788",
                "status": Distributor.STATUS_APPROVED,  # tamper attempt must be ignored
            },
        )
        self.assertRedirects(resp, reverse("distributors:list"))
        created = Distributor.objects.get(license_number="DL-MH-7788")
        self.assertEqual(created.status, Distributor.STATUS_PENDING)

        dup_resp = self.client.post(
            reverse("distributors:apply"),
            {
                "company_name": "Duplicate Corp",
                "contact_person": "Amit",
                "email": "amit@dup.example",
                "phone": "9811111111",
                "region": "West",
                "city": "Mumbai",
                "license_number": "DL-MH-7788",
            },
        )
        self.assertEqual(dup_resp.status_code, 200)
        self.assertIn("license_number", dup_resp.context["form"].errors)
