from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from distributors.models import Distributor
from enquiries.forms import handle_enquiry_form
from products.models import PharmaceuticalProduct
from services.models import ServiceOffering
from .models import CompanyActivity


def home(request):
    featured_products = PharmaceuticalProduct.objects.filter(is_active=True)[:3]
    featured_services = ServiceOffering.objects.filter(is_active=True, is_featured=True)[:3]
    if not featured_services:
        featured_services = ServiceOffering.objects.filter(is_active=True)[:3]
    recent_activities = CompanyActivity.objects.filter(is_published=True)[:3]
    approved_distributors = Distributor.objects.filter(status=Distributor.STATUS_APPROVED)[:2]

    context = {
        "featured_products": featured_products,
        "featured_services": featured_services,
        "recent_activities": recent_activities,
        "approved_distributors": approved_distributors,
        "stats": {
            "products": PharmaceuticalProduct.objects.filter(is_active=True).count(),
            "services": ServiceOffering.objects.filter(is_active=True).count(),
            "distributors": Distributor.objects.filter(status=Distributor.STATUS_APPROVED).count(),
        },
    }
    return render(request, "core/home.html", context)


def about(request):
    context = {
        "stats": {
            "products": PharmaceuticalProduct.objects.filter(is_active=True).count(),
            "services": ServiceOffering.objects.filter(is_active=True).count(),
            "distributors": Distributor.objects.filter(status=Distributor.STATUS_APPROVED).count(),
            "activities": CompanyActivity.objects.filter(is_published=True).count(),
        }
    }
    return render(request, "core/about.html", context)


def healthcare_services(request):
    category = request.GET.get("category", "").strip()
    services = ServiceOffering.objects.filter(is_active=True)
    if category:
        services = services.filter(category=category)

    return render(
        request,
        "core/healthcare_services.html",
        {
            "services": services,
            "categories": ServiceOffering.CATEGORY_CHOICES,
            "selected_category": category,
        },
    )


def activities(request):
    activity_type = request.GET.get("type", "").strip()
    items = CompanyActivity.objects.filter(is_published=True)
    if activity_type:
        items = items.filter(activity_type=activity_type)

    return render(
        request,
        "core/activities.html",
        {
            "activities": items,
            "activity_types": CompanyActivity.TYPE_CHOICES,
            "selected_type": activity_type,
        },
    )


def activity_detail(request, slug):
    activity = get_object_or_404(CompanyActivity, slug=slug, is_published=True)
    return render(request, "core/activity_detail.html", {"activity": activity})


def contact(request):
    form, saved = handle_enquiry_form(
        request,
        success_message="Thank you for contacting us. Our team has received your message.",
    )
    if saved:
        return redirect("core:contact")

    contact_desks = [
        {
            "title": "Product & Medical Information",
            "description": "Formulation specifications, dosage guidance, and pharmacovigilance enquiries.",
            "action_label": "Browse Products",
            "action_url": reverse("products:list"),
        },
        {
            "title": "Healthcare Services & GMP Desk",
            "description": "Contract manufacturing, analytical laboratory testing, and cold-chain support.",
            "action_label": "View Healthcare Services",
            "action_url": reverse("core:healthcare_services"),
        },
        {
            "title": "Distributor & Partner Support",
            "description": "Regional stockist directory checks and authorized distributor onboarding.",
            "action_label": "Distributor Directory",
            "action_url": reverse("distributors:list"),
        },
    ]
    return render(
        request,
        "core/contact.html",
        {"form": form, "contact_desks": contact_desks},
    )


def sitemap(request):
    website_pages = [
        {"route": reverse("core:home"), "module": "core", "access": "Public", "purpose": "Homepage with Header, Hero, Trust Bar, featured products, and Footer"},
        {"route": reverse("core:about"), "module": "core", "access": "Public", "purpose": "About the Company, heritage, and platform modules"},
        {"route": reverse("core:healthcare_services"), "module": "core", "access": "Public", "purpose": "Healthcare services overview and capability directory"},
        {"route": reverse("core:activities"), "module": "core", "access": "Public", "purpose": "Company activities, health outreach, and quality milestones"},
        {"route": reverse("core:contact"), "module": "core", "access": "Public", "purpose": "Contact details, department desks, and message form"},
        {"route": reverse("core:sitemap"), "module": "core", "access": "Public", "purpose": "Requirements summary and site directory"},
        {"route": reverse("core:kickoff"), "module": "core", "access": "Public", "purpose": "Project kickoff agenda and weekly review plan"},
        {"route": reverse("core:ui_ux"), "module": "core", "access": "Public", "purpose": "Homepage UI/UX layout notes and Figma link"},
        {"route": reverse("products:list"), "module": "products", "access": "Public", "purpose": "Active pharmaceutical catalog with search and category filters"},
        {"route": reverse("services:list"), "module": "services", "access": "Public", "purpose": "Manufacturing, QA, regulatory, and cold-chain services"},
        {"route": reverse("distributors:list"), "module": "distributors", "access": "Public", "purpose": "Directory of approved regional distributors"},
        {"route": reverse("distributors:apply"), "module": "distributors", "access": "Public", "purpose": "Distributor application form (pending approval)"},
        {"route": reverse("enquiries:create"), "module": "enquiries", "access": "Public", "purpose": "Product, service, quality, and partnership enquiry form"},
        {"route": reverse("customers:register"), "module": "customers", "access": "Public", "purpose": "Customer account registration"},
        {"route": reverse("customers:login"), "module": "customers", "access": "Public", "purpose": "Customer sign-in"},
        {"route": reverse("customers:portal"), "module": "customers", "access": "Authenticated", "purpose": "Customer organization profile and enquiry history"},
    ]
    admin_modules = [
        {"route": reverse("administration:dashboard"), "module": "administration", "access": "Staff Only (403 otherwise)", "purpose": "Enquiry triage, distributor approval, and product publishing with media uploads"},
        {"route": reverse("admin:index"), "module": "django.contrib.admin", "access": "Staff Only", "purpose": "Django admin console for all registered models"},
    ]
    clarifications = [
        {"topic": "Discovery Timeline", "detail": "Original DOCX specifies 2 weeks, compressed to 1 week in the sprint plan; timeline clarification needed."},
        {"topic": "UI/UX Overlap", "detail": "Design duration is 3 weeks and overlaps Discovery in Week 1; timeline clarification needed."},
        {"topic": "API Scope", "detail": "No separate REST API is specified in the DOCX; features use standard Django views, forms, and ORM."},
    ]
    return render(
        request,
        "core/sitemap.html",
        {"website_pages": website_pages, "admin_modules": admin_modules, "clarifications": clarifications},
    )


def kickoff(request):
    agenda = [
        {"slot": "00-05m", "topic": "Introductions & Contacts", "outcome": "Confirm client stakeholders and primary approver"},
        {"slot": "05-20m", "topic": "Requirements & Sitemap", "outcome": "Walk through pages, modules, and admin workflows"},
        {"slot": "20-30m", "topic": "Timeline Clarifications", "outcome": "Resolve 2-week to 1-week Discovery compression and 3-week design overlap"},
        {"slot": "30-40m", "topic": "Workflow & Responsibilities", "outcome": "Align on development workflow, QA checks, and deliverables"},
        {"slot": "40-50m", "topic": "Content & Assets Handoff", "outcome": "Set target dates for brand assets, copy, and product photos"},
        {"slot": "50-60m", "topic": "Weekly Review Plan", "outcome": "Confirm recurring review slot and feedback turnaround"},
    ]
    weekly_plan = [
        {"week": "Week 1", "focus": "Discovery, Homepage Design & Django Setup", "deliverable": "Requirements & Sitemap, Kickoff Notes, Figma Homepage, and initial Django project"},
        {"week": "Week 2", "focus": "Public Website & Company Pages", "deliverable": "Reusable layout, Home, About, Healthcare Services, Contact, and Company Activities pages"},
        {"week": "Week 3", "focus": "Design Finalization & QA", "deliverable": "Responsive review sign-off and release checks"},
    ]
    return render(request, "core/kickoff.html", {"agenda": agenda, "weekly_plan": weekly_plan})


def ui_ux(request):
    sections = [
        {"name": "Header", "summary": "76px sticky navigation bar aligned to the sitemap with mobile drawer menu below 1040px."},
        {"name": "Hero Section", "summary": "Two-column desktop / stacked mobile layout with main headline, CTAs, and quick portal links."},
        {"name": "Trust Bar", "summary": "Compliance standards, approved distributor badges, and live catalog counts."},
        {"name": "Footer", "summary": "Four-column dark footer linking platform pages, portals, planning docs, and Django Admin."},
    ]
    tokens = [
        {"token": "--bg-canvas", "value": "#FFFFFF", "role": "Page background"},
        {"token": "--bg-surface", "value": "#F8FAFC", "role": "Trust Bar and filter backgrounds"},
        {"token": "--bg-footer", "value": "#0F172A", "role": "Footer background"},
        {"token": "--text-primary", "value": "#0F172A", "role": "Headings and primary text"},
        {"token": "--text-muted", "value": "#475569", "role": "Secondary copy and labels"},
        {"token": "--accent-primary", "value": "#2563EB", "role": "Primary buttons and active links"},
    ]
    return render(
        request,
        "core/ui_ux.html",
        {
            "figma_url": "https://www.figma.com/design/geY6YQdnRFcjHQBWnJMal1",
            "sections": sections,
            "tokens": tokens,
        },
    )
