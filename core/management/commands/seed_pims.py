"""Idempotent management command to seed initial non-sensitive AlbertDavidPIMS catalog data."""

from datetime import date

from django.core.management.base import BaseCommand

from core.models import CompanyActivity
from distributors.models import Distributor
from products.models import PharmaceuticalProduct
from services.models import ServiceOffering


class Command(BaseCommand):
    help = "Seed initial pharmaceutical products, services, and approved distributors (no credentials)."

    def handle(self, *args, **options):
        products = [
            {
                "sku_code": "AD-TAB-500",
                "name": "Albevit-500 Tablets",
                "generic_name": "Paracetamol IP 500 mg",
                "category": PharmaceuticalProduct.CATEGORY_TABLETS,
                "dosage_form": "Film-Coated Tablet",
                "strength": "500 mg",
                "pack_size": "10 x 10 Blister",
                "description": "Standard analgesic and antipyretic oral tablet formulation manufactured under GMP controls.",
            },
            {
                "sku_code": "AD-INJ-100",
                "name": "Cefodav Sterile Injection",
                "generic_name": "Ceftriaxone Sodium IP",
                "category": PharmaceuticalProduct.CATEGORY_INJECTABLES,
                "dosage_form": "Sterile Lyophilized Vial",
                "strength": "1 g",
                "pack_size": "Single Vial + WFI",
                "description": "Broad-spectrum hospital injectable produced in ISO-classified aseptic filling suites.",
            },
            {
                "sku_code": "AD-SYR-200",
                "name": "Pulmoclear Expectorant Syrup",
                "generic_name": "Ambroxol & Guaifenesin",
                "category": PharmaceuticalProduct.CATEGORY_SYRUPS,
                "dosage_form": "Oral Syrup",
                "strength": "15 mg / 5 ml",
                "pack_size": "100 ml Amber Bottle",
                "description": "Mucolytic and expectorant liquid formulation with child-resistant tamper-evident closure.",
            },
        ]

        for item in products:
            PharmaceuticalProduct.objects.get_or_create(sku_code=item["sku_code"], defaults=item)

        services = [
            {
                "title": "WHO-GMP Contract Manufacturing",
                "category": ServiceOffering.CATEGORY_MANUFACTURING,
                "summary": "Dedicated sterile injectable, tablet, and liquid formulation lines for partner brands.",
                "details": "End-to-end formulation scale-up, batch validation, packaging engineering, and release documentation.",
                "is_featured": True,
                "display_order": 1,
            },
            {
                "title": "Analytical Quality Assurance",
                "category": ServiceOffering.CATEGORY_QUALITY,
                "summary": "Stability studies, microbiology testing, and raw-material assay verification.",
                "details": "Equipped QC laboratories supporting HPLC, dissolution profiling, sterility testing, and ICH stability chambers.",
                "is_featured": True,
                "display_order": 2,
            },
            {
                "title": "Cold-Chain & Regional Distribution",
                "category": ServiceOffering.CATEGORY_LOGISTICS,
                "summary": "Temperature-monitored dispatch across regional depots and authorized hospital stockists.",
                "details": "GDP-compliant warehousing with batch traceability and regional distributor fulfillment support.",
                "is_featured": True,
                "display_order": 3,
            },
        ]

        for item in services:
            ServiceOffering.objects.get_or_create(title=item["title"], defaults=item)

        distributors = [
            {
                "license_number": "DL-WB-2026-0101",
                "company_name": "Eastern MedSupply Distributors",
                "contact_person": "Anirban Sen",
                "email": "orders@easternmedsupply.example",
                "phone": "+91 33 4000 1122",
                "region": "East",
                "city": "Kolkata",
                "status": Distributor.STATUS_APPROVED,
            },
            {
                "license_number": "DL-MH-2026-0204",
                "company_name": "Sahyadri Pharma Logistics",
                "contact_person": "Meera Kulkarni",
                "email": "desk@sahyadripharma.example",
                "phone": "+91 22 4100 3344",
                "region": "West",
                "city": "Mumbai",
                "status": Distributor.STATUS_APPROVED,
            },
        ]

        for item in distributors:
            Distributor.objects.get_or_create(license_number=item["license_number"], defaults=item)

        activities = [
            {
                "title": "Regional Medical & Respiratory Care Outreach",
                "activity_type": CompanyActivity.TYPE_COMMUNITY,
                "event_date": date(2026, 11, 18),
                "location": "Kolkata & District Clinics",
                "summary": "Supported community screening and physician education sessions covering respiratory and primary care formulations.",
                "details": "Medical field teams coordinated with local clinicians to distribute product literature, review dosage guidance, and collect feedback on pack usability.",
                "is_published": True,
            },
            {
                "title": "Sterile Injectable Suite Environmental Qualification",
                "activity_type": CompanyActivity.TYPE_QUALITY,
                "event_date": date(2026, 10, 9),
                "location": "Manufacturing Facility",
                "summary": "Completed scheduled annual aseptic media-fill and HVAC particle-count qualification across sterile vial lines.",
                "details": "Quality Assurance and Engineering teams verified Grade A/B cleanroom compliance, filter integrity records, and batch documentation controls.",
                "is_published": True,
            },
            {
                "title": "Hospital Pharmacist Formulary Briefing",
                "activity_type": CompanyActivity.TYPE_HEALTHCARE,
                "event_date": date(2026, 9, 24),
                "location": "Mumbai & Western Region",
                "summary": "Hosted technical briefing on stability data, cold-chain handling, and institutional supply coordination.",
                "details": "Reviewed hospital parenteral preparation protocols, shelf-life stability documentation, and direct regional depot ordering channels.",
                "is_published": True,
            },
        ]

        for item in activities:
            CompanyActivity.objects.get_or_create(title=item["title"], defaults=item)

        self.stdout.write(self.style.SUCCESS("AlbertDavidPIMS initial sample catalog seeded."))
