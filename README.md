# Class Assignment Help Redesign

## Project Title and Overview

Class Assignment Help Redesign is a modular academic support platform under
active development. The project provides a Django foundation and a public
frontend concept for organizing academic guidance, learning resources, and
future customer workflows.

The current release covers the Week 1 project foundation and the Week 2
frontend redesign. Login, registration, order submission, payment processing,
and contact enquiry processing are not operational features.

## Table of Contents

1. [Project Title and Overview](#project-title-and-overview)
2. [Development Milestones](#development-milestones)
3. [Technology Stack](#technology-stack)
4. [Project Architecture](#project-architecture)
5. [Website Pages and URL Routes](#website-pages-and-url-routes)
6. [Frontend Design System](#frontend-design-system)
7. [Homepage Features](#homepage-features)
8. [Reusable Template Architecture](#reusable-template-architecture)
9. [Local Development Setup](#local-development-setup)
10. [Testing and Quality Assurance](#testing-and-quality-assurance)
11. [Security Practices](#security-practices)
12. [Current Limitations](#current-limitations)
13. [Future Development](#future-development)
14. [Developer Information](#developer-information)

## Development Milestones

### Week 1 — Django Foundation

Week 1 established the project structure and initial application foundation:

- Initialized the Django project and configuration.
- Created and registered six modular Django applications.
- Configured root and namespaced application URL routes.
- Configured SQLite for local development.
- Added environment-based settings for the Django secret key, debug mode, and
  allowed hosts.
- Established shared Django templates and an initial public frontend.
- Configured static and media file locations.
- Added an automated test suite covering project configuration, pages,
  routes, and access controls.

The Week 1 verification record reported 35 passing tests. This is a
historical Week 1 result, not a test result for the current Week 2
implementation.

### Week 2 — Common Layout and Public Frontend

Week 2 extends the public frontend and shared template architecture:

- Added a reusable header include around the shared navigation.
- Updated the common base layout and footer.
- Redesigned the homepage while preserving its section anchors.
- Added dedicated public Services and Pricing pages.
- Improved the public customer account overview.
- Added separate Login and Register placeholder pages.
- Added responsive layouts and navigation behavior for desktop, tablet, and
  mobile widths.
- Extended the existing light and dark themes and frontend design tokens.
- Improved navigation state, keyboard focus handling, and FAQ disclosure
  behavior.

The service categories and workspace illustrations describe planned
functionality. Pricing information remains pending company details.

## Technology Stack

| Technology | Version / Type | Purpose |
| --- | --- | --- |
| Python | 3.13.7 | Application runtime |
| Django | 5.2.20 | Web framework, routing, templates, authentication middleware, and admin |
| SQLite | Python standard distribution | Local development database |
| Django Template Language | Django 5.2 | Server-rendered templates and template inheritance |
| HTML | HTML5 | Semantic page structure |
| CSS | CSS3 | Responsive layout, themes, and component styling |
| JavaScript | Vanilla JavaScript | Navigation, theme, FAQ, and scroll interactions |
| SVG | Inline SVG and local SVG | Interface illustrations and favicon |
| python-dotenv | 1.2.5 | Load local environment variables |
| asgiref | 3.14.0 | ASGI support dependency |
| sqlparse | 0.6.1 | SQL parsing dependency used by Django |
| tzdata | 2026.6 | Time-zone data |

Pinned Python dependencies are listed in [`requirements.txt`](requirements.txt).
The frontend does not require a JavaScript package manager or external
frontend framework.

## Project Architecture

The repository separates the Django application (`web/`) from reserved API
placeholders (`api/`). Local-only files such as `.env`, `.venv/`, and the
SQLite database are not shown in this tree.

```text
class-assignment-help-redesign/
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
├── api/
│   ├── app_admin/
│   ├── authentication/
│   ├── enquiries/
│   └── resources/
└── web/
    ├── manage.py
    ├── config/
    │   ├── asgi.py
    │   ├── settings.py
    │   ├── urls.py
    │   └── wsgi.py
    ├── apps/
    │   ├── admin_web/
    │   ├── content/
    │   ├── enquiries/
    │   ├── learners/
    │   ├── orders/
    │   └── payments/
    │       # Each app contains admin.py, apps.py, models.py, tests.py,
    │       # urls.py, views.py, and migrations/__init__.py.
    ├── templates/
    │   ├── base.html
    │   ├── includes/
    │   │   ├── footer.html
    │   │   ├── header.html
    │   │   └── navbar.html
    │   ├── admin_web/index.html
    │   ├── content/
    │   │   ├── home.html
    │   │   ├── pricing.html
    │   │   └── services.html
    │   ├── enquiries/index.html
    │   ├── learners/
    │   │   ├── index.html
    │   │   ├── login.html
    │   │   └── register.html
    │   ├── orders/index.html
    │   └── payments/index.html
    ├── static/
    │   ├── css/style.css
    │   ├── images/favicon.svg
    │   └── js/main.js
    └── media/
```

The six Django applications have the following responsibilities:

| Application | Responsibility | Current implementation |
| --- | --- | --- |
| `content` | Public website content | Homepage, planned Services page, and Pricing information page |
| `learners` | Customer-facing account entry points | Public account overview and Login/Register placeholders |
| `orders` | Customer order area | Placeholder protected by Django's login requirement |
| `admin_web` | Application administration dashboard | Placeholder restricted to staff users |
| `payments` | Customer payment area | Placeholder protected by Django's login requirement |
| `enquiries` | Public contact information | Public placeholder; it does not process enquiries |

The `api/` directories are reserved placeholders. API endpoints and API
functionality have not been implemented.

## Website Pages and URL Routes

| Page | URL | Django URL name | Access |
| --- | --- | --- | --- |
| Home | `/` | `content:home` | Public |
| Services | `/services/` | `content:services` | Public; proposed categories |
| Pricing | `/pricing/` | `content:pricing` | Public; official pricing pending |
| Account Overview | `/accounts/` | `learners:index` | Public placeholder |
| Login | `/accounts/login/` | `learners:login` | Public placeholder |
| Register | `/accounts/register/` | `learners:register` | Public placeholder |
| Orders | `/orders/` | `orders:index` | Authenticated users |
| Payments | `/payments/` | `payments:index` | Authenticated users |
| Contact | `/contact/` | `enquiries:index` | Public placeholder |
| Admin Dashboard | `/dashboard/` | `admin_web:index` | Active staff users |
| Django Administration | `/admin/` | `admin:index` | Django admin authorization |

The Login and Register routes render information pages only. Anonymous
requests to `/orders/` and `/payments/` are redirected to the public account
overview with a `next` parameter; the placeholders do not authenticate users
or process that parameter. The dashboard uses a staff-only access decorator.
Django Administration uses Django's built-in authorization.

## Frontend Design System

### Brand and theme colors

The design uses centralized CSS custom properties in
[`web/static/css/style.css`](web/static/css/style.css).

| Role | Light theme / brand | Dark theme |
| --- | --- | --- |
| Primary blue | `#2563EB` | `#2563EB` |
| Electric blue | `#3B82F6` | `#3B82F6` |
| Violet | `#7C3AED` | `#7C3AED` |
| Sky blue | `#38BDF8` | `#38BDF8` |
| Cyan accent | `#06B6D4` | `#06B6D4` |
| Main surface | `#FFFFFF` | `#111827` |
| Soft surface | `#F8FAFC` | `#172033` |
| Primary text | `#0F172A` | `#F1F5F9` |
| Secondary text | `#475569` | `#94A3B8` |
| Border | `#E2E8F0` | `#273449` |
| Navy brand surface | `#0B1120` | `#0B1120` |

The homepage hero uses a deep navy treatment (`#080D19`). Gradients are used
selectively for emphasis and calls to action.

### Typography and reusable components

The typography stack starts with Inter and falls back to system sans-serif
fonts; the project does not download fonts from a CDN. Responsive headings
use `clamp()`. Shared styles cover buttons, breadcrumbs, service and feature
cards, status notices, process steps, FAQ items, account entry cards, and
call-to-action sections.

### Responsive behavior and navigation

The CSS includes breakpoints at 1200px, 1024px, 768px, 560px, 480px, and
380px; the layout has a 320px minimum viewport width. The mobile navigation
appears at 768px and includes an expanded state, Escape-to-close behavior,
link selection handling, and scroll locking while open. Current route and
homepage section states are reflected through active styling and
`aria-current`.

### Themes, motion, and accessibility

The initial theme follows the saved preference or the operating-system color
scheme. The theme control updates and stores the selected preference. CSS and
JavaScript provide hover transitions, hero/reveal animations, a restrained
floating illustration, and FAQ disclosure behavior. Reduced-motion
preferences are respected.

The shared layout includes a skip link and semantic main landmark. Navigation
and FAQ controls use native links/buttons, visible focus styling, and
appropriate ARIA state. FAQ answers remain available when JavaScript is
disabled. This documentation does not claim formal WCAG certification.

### SVG assets

[`web/static/images/favicon.svg`](web/static/images/favicon.svg) is the local
SVG image asset. Homepage and page illustrations are rendered with inline SVG
and CSS; the project does not use remote image hotlinks.

## Homepage Features

The homepage is implemented in
[`web/templates/content/home.html`](web/templates/content/home.html) and
contains:

1. A compact development announcement.
2. The “Learn Smarter. Grow Further. Achieve More.” hero, with Login,
   Register, Services, and protected order-area entry links.
3. A platform introduction and planned platform highlights.
4. Proposed academic service categories.
5. Platform design goals and benefits.
6. A four-step planned workflow.
7. A clearly labelled conceptual customer workspace preview.
8. A Pricing CTA stating that official pricing is pending.
9. An FAQ preview.
10. Final Register, Login, and Contact calls to action.

The service categories and workflow describe planned capabilities. The
customer workspace is illustrative; there are no real customer records.
Account authentication, order submission, and enquiry processing are not
provided by these homepage sections.

## Reusable Template Architecture

Pages inherit from `base.html`, which provides the document shell, static
asset references, theme initialization, skip link, main landmark, shared
header, footer, and back-to-top control:

```text
base.html
├── includes/header.html
│   └── includes/navbar.html
├── Page content block
└── includes/footer.html
```

The header include owns the semantic site header and composes the navigation
include. Public and application pages extend the same base template and fill
its content block. Shared components keep branding and navigation consistent
and reduce duplicated layout markup.

## Local Development Setup

The following instructions are for **Windows Command Prompt (CMD)**. They
describe local setup; no commands were executed while updating this README.

1. Clone the repository and enter its directory:

   ```bat
   git clone https://github.com/mr-ronak/class-assignment-help-redesign.git
   cd class-assignment-help-redesign
   ```

2. Select the Week 2 development branch:

   ```bat
   git checkout feature/week-2-common-layout-homepage-redesign
   ```

3. Create and activate a Python 3.13 virtual environment:

   ```bat
   py -3.13 -m venv .venv
   .venv\Scripts\activate.bat
   ```

4. Install the pinned dependencies:

   ```bat
   python -m pip install -r requirements.txt
   ```

5. Create the local environment file from the example:

   ```bat
   copy .env.example .env
   ```

6. Generate a unique Django secret key:

   ```bat
   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```

   Edit the local `.env` file and replace the example secret with the
   generated value. Use local-development settings such as:

   ```dotenv
   DJANGO_SECRET_KEY=<replace-with-a-unique-generated-secret>
   DJANGO_DEBUG=True
   DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
   ```

   Do not commit the real `.env` file or share its secret.

7. Apply migrations and optionally create a local administrator:

   ```bat
   python web\manage.py migrate
   python web\manage.py createsuperuser
   ```

8. Start the development server:

   ```bat
   python web\manage.py runserver
   ```

   The local site is normally available at
   [http://127.0.0.1:8000/](http://127.0.0.1:8000/).

## Testing and Quality Assurance

### Automated tests

The existing suite contains 35 tests across the six applications:

| Application test module | Test count | Main coverage |
| --- | ---: | --- |
| `apps.content` | 13 | Configuration, routes, templates, static assets, homepage, and public-page responses |
| `apps.learners` | 3 | Public account overview and placeholder content |
| `apps.orders` | 5 | Anonymous redirect, protected content, authenticated access, and template |
| `apps.admin_web` | 5 | Staff restrictions and Django admin route |
| `apps.payments` | 5 | Anonymous redirect, protected content, authenticated access, and template |
| `apps.enquiries` | 4 | Public contact placeholder, shared layout, and links |
| **Total** | **35** | |

On 30 December 2026, the existing Week 1 automated regression suite was
successfully executed against the Week 2 implementation:

| Verification | Result |
| --- | --- |
| Existing automated regression tests | 35 |
| Passed | 35 |
| Failed | 0 |
| Pass rate | 100% |
| Execution time | 7.345 seconds |
| Django system check | No issues identified |
| Python dependency check | No broken requirements found |
| Migration check | No changes detected |
| Tracked code whitespace check | Passed |
| Sensitive files | `.env`, `.venv`, and `web/db.sqlite3` are ignored and not tracked |

No additional Week 2 automated tests were created. The automated regression
suite does not verify visual appearance, browser responsiveness, or
JavaScript interactions.

For future runs, execute the Django system check and application test suite
from the repository root with Windows CMD:

```bat
cd web
python manage.py check
python manage.py test apps.content apps.learners apps.orders apps.admin_web apps.payments apps.enquiries --verbosity 2
cd ..
```

The project uses Django's test runner; running these commands is left to the
developer.

### Manual quality assurance

The developer confirmed that all **28 of 28 Week 2 manual frontend checklist
items** were completed. Manual review covers the frontend and access-control
areas below; these checks are distinct from the automated regression suite:

- Homepage and public pages at desktop, tablet, and narrow-mobile widths,
  including 1920, 1440, 1280, 1024, 768, 430, 390, 360, and 320 pixels.
- Navigation destinations, homepage fragments, mobile menu open/close, and
  keyboard focus.
- Light and dark themes, including text contrast and theme persistence.
- FAQ keyboard operation, `aria-expanded` state, and behavior without
  JavaScript.
- Login/Register placeholder messaging and absence of credential forms.
- Anonymous redirects from Orders and Payments, authenticated access, and
  staff-only dashboard access.
- Horizontal scrolling, clipped content, footer links, and local SVG assets.

## Security Practices

- Django requires `DJANGO_SECRET_KEY` from the environment and rejects a
  missing value or the example placeholder.
- `.gitignore` excludes `.env` and `.env.*` while allowing `.env.example`.
- `.gitignore` excludes `.venv/` and other common virtual-environment names.
- The local SQLite database (`web/db.sqlite3`), journal, and SQLite WAL/SHM
  files are ignored.
- Django authentication middleware is enabled.
- Orders and Payments require an authenticated Django user.
- The application dashboard is staff-only; Django Administration uses
  Django's own authorization.
- Login and Register pages are informational placeholders and collect no
  credentials.
- Development media serving is added only when `DEBUG` is enabled.

These are source-level project practices, not a production security audit.

## Current Limitations

- Customer authentication is not implemented.
- Customer registration is not implemented; Login and Register are
  intentional placeholders.
- Actual assignment order submission is not implemented. The protected
  Orders page is a placeholder.
- Payment processing and gateway integration are not implemented.
- Official pricing information is pending company-provided details.
- Contact enquiry processing and a working enquiry form are not implemented.
- The customer workspace and dashboard-style content are illustrative;
  demonstration content is not live customer data.
- Administrative CRUD workflows are not implemented.
- The `api/` directories contain placeholders, not API endpoints.
- The project is under development and is not presented as a production-ready
  business service.

## Future Development

Future milestones may address customer authentication and registration,
customer profiles, order submission and management, confirmed service and
pricing content, enquiry handling, payment integration, administrative
workflows, API endpoints, and production deployment. The scope and order of
these changes remain subject to company requirements.

## Developer Information

- **Developer:** Ronak Parmar
- **Project:** Class Assignment Help Redesign
- **GitHub:** [github.com/mr-ronak](https://github.com/mr-ronak)
