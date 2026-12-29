# Requirements and Sitemap

Project: **AlbertDavidPIMS**  
In-app route: `/sitemap/`

## Scope & Prerequisites

Before locking final requirements, confirm proposal approval, the signed agreement, initial payment, and client sign-off on the page inventory below.

API note: the specification does not call for a separate REST API. All features use Django views, URL routing, forms, and the Django ORM on SQLite.

## Application Modules

- **core**: shared `base.html`, homepage (`/`), about (`/about/`), healthcare services (`/healthcare-services/`), company activities (`/activities/`, `/activities/<slug>/`), contact (`/contact/`), sitemap (`/sitemap/`), kickoff plan (`/kickoff/`), and UI/UX notes (`/ui-ux/`).
- **products**: `PharmaceuticalProduct` model, active product catalog (`/products/`) with keyword/category filters, and product detail pages (`/products/<slug>/`).
- **services**: `ServiceOffering` model, service directory (`/services/`), and detail pages (`/services/<slug>/`).
- **enquiries**: `Enquiry` model and `EnquiryForm` (`/enquiries/`) with validation and confirmation page (`/enquiries/submitted/`).
- **distributors**: `Distributor` model, approved-only public directory (`/distributors/`), and onboarding form (`/distributors/apply/`) saving new applicants as `pending`.
- **customers**: `CustomerProfile` model, registration (`/customers/register/`), login/logout, and `@login_required` portal (`/customers/portal/`).
- **administration**: staff-only management hub (`/administration/`) returning HTTP 403 for non-staff accounts, plus Django Admin (`/admin/`).

## Sitemap Summary

Public routes:
- `/` - Homepage (Header, Hero, Trust Bar, featured products, Footer)
- `/about/` - About the Company
- `/healthcare-services/` - Healthcare Services overview and category filtering
- `/activities/` and `/activities/<slug>/` - Published company activities and detail view
- `/contact/` - Company contact desks and validated message form
- `/sitemap/` - Requirements and sitemap summary
- `/kickoff/` - Kickoff agenda and weekly review plan
- `/ui-ux/` - Homepage UI/UX notes and Figma link
- `/products/` and `/products/<slug>/` - Active product catalog and detail view
- `/services/` and `/services/<slug>/` - Active services and detail view
- `/distributors/` and `/distributors/apply/` - Approved directory and application form
- `/enquiries/` and `/enquiries/submitted/` - Enquiry form and confirmation
- `/customers/register/`, `/customers/login/`, `/customers/portal/` - Customer accounts

Admin routes:
- `/administration/` - Enquiry triage, distributor approval, and product creation with `media/` uploads
- `/admin/` - Django ORM admin console

## Open Schedule Notes

1. **Discovery timeline**: the original DOCX lists 2 weeks for Discovery, while the sprint plan compresses it to 1 week. Needs client/PM confirmation.
2. **Design overlap**: UI/UX runs for 3 weeks and overlaps Discovery starting in Week 1, using the initial sitemap for the Homepage layout.
