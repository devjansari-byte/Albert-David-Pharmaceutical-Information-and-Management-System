# Homepage UI/UX Notes

Project: **AlbertDavidPIMS**  
Figma File: [Task Project — Week 1 Homepage Design](https://www.figma.com/design/geY6YQdnRFcjHQBWnJMal1)  
Static Preview: [design/index.html](../design/index.html)  
Live Django View: [templates/core/home.html](../templates/core/home.html) (`/`, `/ui-ux/`)

## Breakpoints & Grid

- **Desktop (1440px)**: 1200px container, 12 columns, 24px gutter
- **Tablet (768px)**: 704px container, 8 columns, 20px gutter
- **Mobile (375px)**: 343px container, 4 columns, 16px gutter

## Color Tokens

- `--bg-canvas`: `#FFFFFF` (page background)
- `--bg-surface`: `#F8FAFC` (Trust Bar and filter bars)
- `--bg-footer`: `#0F172A` (dark footer background)
- `--text-primary`: `#0F172A` (headings and body text)
- `--text-muted`: `#475569` (labels and secondary text)
- `--accent-primary`: `#2563EB` (primary buttons and active highlights — swap once final brand palette arrives)
- `--border-subtle`: `#E2E8F0` (card and section dividers)

## Homepage Sections

1. **Header**: 76px sticky bar with brand mark, primary links (`Home`, `Products`, `Services`, `Distributors`, `Enquiries`, `About`), portal/enquiry CTA, and a collapsible drawer below 960px.
2. **Hero Section**: two-column split on desktop (headline, summary, and primary/secondary CTAs alongside the portal quick-access card), stacking vertically on tablet and mobile.
3. **Trust Bar**: compliance and partner strip (`WHO-GMP Certified`, `ISO Quality Labs`, `GDP Cold-Chain`, `Regulatory QA`, plus approved distributors) paired with live counts for products, services, and distributors.
4. **Footer**: four-column dark footer covering Platform links, Partners & Access, Resources & Enquiries, and legal bar.

## Schedule Note

Design spans 3 weeks and overlaps Discovery in Week 1. No API integration is required during the UI/UX phase.
