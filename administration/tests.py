import io
import shutil
import tempfile

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from distributors.models import Distributor
from enquiries.models import Enquiry
from products.models import PharmaceuticalProduct

User = get_user_model()


def _create_test_png() -> SimpleUploadedFile:
    buf = io.BytesIO()
    Image.new("RGB", (32, 32), color=(37, 99, 235)).save(buf, format="PNG")
    buf.seek(0)
    return SimpleUploadedFile("sample_tablet.png", buf.read(), content_type="image/png")


class AdministrationPermissionsAndActionsTests(TestCase):
    """Tests for staff-only permissions and administration management actions."""

    def setUp(self):
        self.temp_media = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.temp_media, True)

        self.customer = User.objects.create_user(
            username="regular_customer",
            email="cust@example.com",
            password="CustomerPass#2026!",
            is_staff=False,
        )
        self.staff_user = User.objects.create_user(
            username="pims_staff",
            email="staff@albertdavid.example",
            password="StaffPass#2026!",
            is_staff=True,
        )
        self.enquiry = Enquiry.objects.create(
            full_name="Test Buyer",
            email="buyer@example.com",
            phone="9876543210",
            message="Interested in bulk syrup supply.",
        )
        self.distributor = Distributor.objects.create(
            company_name="Pending Logistics",
            contact_person="Vikram",
            email="vikram@logistics.example",
            phone="9876543210",
            region="East",
            city="Kolkata",
            license_number="DL-WB-8811",
            status=Distributor.STATUS_PENDING,
        )

    def test_anonymous_and_non_staff_blocked_from_administration(self):
        anon_resp = self.client.get(reverse("administration:dashboard"))
        self.assertRedirects(anon_resp, f"{reverse('customers:login')}?next={reverse('administration:dashboard')}")

        self.client.force_login(self.customer)
        cust_resp = self.client.get(reverse("administration:dashboard"))
        self.assertEqual(cust_resp.status_code, 403)

        post_resp = self.client.post(
            reverse("administration:update_distributor_status", args=[self.distributor.pk]),
            {"status": Distributor.STATUS_APPROVED},
        )
        self.assertEqual(post_resp.status_code, 403)
        self.distributor.refresh_from_db()
        self.assertEqual(self.distributor.status, Distributor.STATUS_PENDING)

    def test_staff_can_approve_distributor_update_enquiry_and_upload_product_media(self):
        self.client.force_login(self.staff_user)

        dash_resp = self.client.get(reverse("administration:dashboard"))
        self.assertEqual(dash_resp.status_code, 200)

        self.client.post(
            reverse("administration:update_enquiry_status", args=[self.enquiry.pk]),
            {"status": Enquiry.STATUS_RESOLVED},
        )
        self.enquiry.refresh_from_db()
        self.assertEqual(self.enquiry.status, Enquiry.STATUS_RESOLVED)

        self.client.post(
            reverse("administration:update_distributor_status", args=[self.distributor.pk]),
            {"status": Distributor.STATUS_APPROVED},
        )
        self.distributor.refresh_from_db()
        self.assertEqual(self.distributor.status, Distributor.STATUS_APPROVED)

        with override_settings(MEDIA_ROOT=self.temp_media):
            create_resp = self.client.post(
                reverse("administration:create_product"),
                {
                    "name": "DavidVit Capsules",
                    "generic_name": "Multivitamin Complex",
                    "sku_code": "AD-CAP-901",
                    "category": PharmaceuticalProduct.CATEGORY_CAPSULES,
                    "dosage_form": "Softgel Capsule",
                    "strength": "500 mg",
                    "pack_size": "3 x 10",
                    "description": "Nutritional capsule formulation.",
                    "product_image": _create_test_png(),
                    "is_active": "on",
                },
            )
            self.assertRedirects(create_resp, reverse("administration:dashboard"))
            prod = PharmaceuticalProduct.objects.get(sku_code="AD-CAP-901")
            self.assertTrue(bool(prod.product_image.name))
