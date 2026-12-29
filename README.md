# Albert-David-Pharmaceutical-Information-and-Management-System (`AlbertDavidPIMS`)

Albert David is a web-based pharmaceutical information and management system developed using Python Django. The application provides information about pharmaceutical products, healthcare services, and company activities. Customers can explore product details and submit enquiries, while distributors can access relevant product and business workflows.

## Project Layout

- `AlbertDavidPIMS/`: project settings, environment key loader, root URLs, WSGI/ASGI entrypoints
- `core/`: homepage, about the company, healthcare services, company activities (`CompanyActivity`), contact page, sitemap/kickoff/UI-UX pages, shared validators, and `seed_pims` command
- `products/`: pharmaceutical formulations, SKU search, category filtering, and product detail pages
- `services/`: manufacturing, quality assurance, regulatory, and logistics services
- `enquiries/`: enquiry submission form with validation and optional product selection
- `distributors/`: approved distributor directory and onboarding form (new submissions stay pending until approved)
- `customers/`: account registration, login/logout, and customer portal
- `administration/`: staff-only dashboard (`is_staff` required) for enquiry status updates, distributor approval, and product creation
- `templates/`, `static/`, `media/`: shared base layout, CSS/JS assets, and local upload directory
- `docs/` and `design/`: discovery notes, kickoff plan, UI/UX notes, and standalone HTML preview

## Local Setup

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_pims
.\.venv\Scripts\python.exe manage.py test -v 2
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```

For local environment overrides, copy `.env.example` to `.env` and set `DJANGO_SECRET_KEY`. Do not commit `.env`, `.django_secret_key`, `db.sqlite3`, or files uploaded under `media/`.

## Related Docs

- [Requirements and Sitemap](docs/01-requirements-and-sitemap.md)
- [Kickoff and Weekly Review Plan](docs/02-kickoff-and-weekly-review-plan.md)
- [Homepage UI/UX Notes](docs/03-homepage-ui-ux-spec.md)
- [Figma Homepage File](https://www.figma.com/design/geY6YQdnRFcjHQBWnJMal1)
