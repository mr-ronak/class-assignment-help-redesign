# Class Assignment Help Redesign

### A modular Django foundation for a modern academic support platform

Class Assignment Help Redesign is a Week 1 project foundation built with Django. It establishes the project structure, initial public-facing frontend and separate application modules for future customer and administrative workflows.

> **Development status:** This repository represents an initial development milestone. Several pages are frontend placeholders; the platform is not a production-ready business service.

## Table of Contents

- [Project Overview](#project-overview)
- [Current Milestone](#current-milestone)
- [Technology Stack](#technology-stack)
- [Implemented Features](#implemented-features)
- [Project Architecture](#project-architecture)
- [Application Modules](#application-modules)
- [URL Routes](#url-routes)
- [Local Installation Guide](#local-installation-guide)
- [Environment Configuration](#environment-configuration)
- [Database Initialization](#database-initialization)
- [Running the Project](#running-the-project)
- [Automated Testing](#automated-testing)
- [Security and Access Control](#security-and-access-control)
- [Frontend Design](#frontend-design)
- [Current Limitations](#current-limitations)
- [Potential Future Development](#potential-future-development)
- [Developer Information](#developer-information)

## Project Overview

The project establishes a modular Django foundation for an academic support platform. Public content, customer-facing pages and administrative pages are separated into six Django applications, with shared templates and static assets under the `web/` project.

The current milestone focuses on project initialization, application structure, the frontend foundation and automated tests. It does not implement the platform's future business workflows.

## Current Milestone

**Week 1 — Project Initialization and Folder Structure**

Completed objectives include:

- Initialize the Django project and its configuration.
- Create six custom Django applications and register them.
- Establish named routes for the public site and application modules.
- Create a shared template and static-asset structure.
- Build an initial responsive public homepage and module placeholders.
- Configure environment-based secret loading, SQLite, static files and media files.
- Add automated tests for configuration, public pages, routes and access controls.

## Technology Stack

| Technology | Version / Type | Purpose |
| --- | --- | --- |
| Python | 3.13.7 | Application runtime |
| Django | 5.2.20 | Web framework, routing, templates and authentication primitives |
| SQLite | Included with Python | Local development database |
| Django Template Language | Django 5.2 | Server-rendered page templates |
| HTML5 | — | Semantic page structure |
| CSS3 | — | Responsive layouts, themes and presentation |
| Vanilla JavaScript | — | Lightweight frontend interactions |
| SVG | — | Original lightweight interface illustrations and favicon |
| python-dotenv | 1.2.5 | Load local environment variables from `.env` |
| asgiref | 3.14.0 | ASGI support dependency |
| sqlparse | 0.6.1 | SQL parsing dependency used by Django |
| tzdata | 2026.6 | Time-zone data dependency |
| Git and GitHub | — | Version control and repository hosting |

The exact Python package pins are listed in [`requirements.txt`](requirements.txt).

## Implemented Features

- Modular Django project with six custom applications.
- Responsive public homepage and shared template inheritance.
- Customer accounts landing-page placeholder.
- Assignment orders page placeholder.
- Staff-restricted administration dashboard placeholder.
- Payment management page placeholder.
- Contact enquiries page placeholder.
- Light and dark frontend themes.
- Responsive navigation and an accessible FAQ accordion.
- Scroll reveal and other lightweight interface animations.
- Static and media configuration.
- Environment-based Django secret configuration.
- Authentication-based restrictions on orders and payments, plus staff-only dashboard access.
- Automated Django test suite for initialization, page rendering and access control.

Placeholder pages describe planned capability and do not represent working business functionality.

## Project Architecture

The source tree below omits local-only files such as `.env`, virtual environments, Python caches and the SQLite database. Generated `staticfiles/` output is also excluded.

```text
class-assignment-help-redesign/
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
├── api/
│   ├── app_admin/
│   │   └── .gitkeep
│   ├── authentication/
│   │   └── .gitkeep
│   ├── enquiries/
│   │   └── .gitkeep
│   └── resources/
│       └── .gitkeep
└── web/
    ├── manage.py
    ├── config/
    │   ├── __init__.py
    │   ├── asgi.py
    │   ├── .gitkeep
    │   ├── settings.py
    │   ├── urls.py
    │   └── wsgi.py
    ├── apps/
    │   ├── __init__.py
    │   ├── admin_web/
    │   │   └── .gitkeep
    │   ├── content/
    │   │   └── .gitkeep
    │   ├── enquiries/
    │   │   └── .gitkeep
    │   ├── learners/
    │   │   └── .gitkeep
    │   ├── orders/
    │   └── payments/
    ├── templates/
    │   ├── .gitkeep
    │   ├── base.html
    │   ├── includes/
    │   │   ├── footer.html
    │   │   └── navbar.html
    │   ├── admin_web/index.html
    │   ├── content/home.html
    │   ├── enquiries/index.html
    │   ├── learners/index.html
    │   ├── orders/index.html
    │   └── payments/index.html
    ├── static/
    │   ├── .gitkeep
    │   ├── css/style.css
    │   ├── images/
    │   │   ├── .gitkeep
    │   │   └── favicon.svg
    │   └── js/main.js
    └── media/
        └── .gitkeep
```

Each custom application directory contains `admin.py`, `apps.py`, `models.py`, `tests.py`, `urls.py`, `views.py` and a `migrations/` package.

The `api/` directories are reserved for possible future API implementation. They currently contain directory placeholders rather than API functionality.

## Application Modules

| Application | Responsibility | Current status |
| --- | --- | --- |
| `content` | Public homepage and platform information | Initial public page implemented |
| `learners` | Customer account area | Public placeholder; customer authentication workflows are not implemented |
| `orders` | Customer assignment-order area | Placeholder protected by Django login requirement |
| `admin_web` | Application-specific administration dashboard | Placeholder protected to staff users |
| `payments` | Customer payment-management area | Placeholder protected by Django login requirement |
| `enquiries` | Public contact and enquiry information | Placeholder; enquiry processing is not implemented |

## URL Routes

| URL | Django URL name | Access |
| --- | --- | --- |
| `/` | `content:home` | Public |
| `/accounts/` | `learners:index` | Public account landing page; not a login endpoint |
| `/orders/` | `orders:index` | Authenticated users |
| `/dashboard/` | `admin_web:index` | Active staff users |
| `/payments/` | `payments:index` | Authenticated users |
| `/contact/` | `enquiries:index` | Public |
| `/admin/` | `admin:index` | Django administration; requires an authorized staff account |

Anonymous requests to `/orders/` and `/payments/` are redirected to `/accounts/`. The customer login and registration workflows are not yet implemented, so these routes do not provide a way to create or authenticate a customer account.

## Local Installation Guide

The following commands are for **Windows Command Prompt (CMD)**. Choose any suitable local parent directory; the project does not require a particular absolute path.

1. Clone the repository:

   ```bat
   git clone https://github.com/mr-ronak/class-assignment-help-redesign.git
   ```

2. Enter the cloned project and select the Week 1 branch:

   ```bat
   cd class-assignment-help-redesign
   git checkout feature/week-1-django-initialization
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

5. Create the local environment file:

   ```bat
   copy .env.example .env
   ```

6. Generate a unique Django secret key:

   ```bat
   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```

   Open the local `.env` file in an editor. Replace the example secret with the generated value and set the local development variables described below.

7. Apply database migrations:

   ```bat
   python web\manage.py migrate
   ```

8. Optionally create a local Django administration user:

   ```bat
   python web\manage.py createsuperuser
   ```

   Enter credentials locally when prompted. Do not put administrator credentials in this repository or in this README.

9. Start the local development server:

   ```bat
   python web\manage.py runserver
   ```

## Environment Configuration

Django settings load `.env` from the repository root. Create it from `.env.example` and configure these values for local development:

```dotenv
DJANGO_SECRET_KEY=<replace-with-a-unique-generated-secret>
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
```

| Variable | Purpose |
| --- | --- |
| `DJANGO_SECRET_KEY` | Django cryptographic signing key; replace the example value with a unique generated secret |
| `DJANGO_DEBUG` | Enables development diagnostics when set to `True`; use `False` outside local development |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated host names accepted by Django, such as `localhost,127.0.0.1` |

The secret-generation command in the installation steps uses Django's built-in `get_random_secret_key()` utility. Keep the resulting value private. The actual `.env` file must never be committed or shared; `.gitignore` excludes it. `DEBUG=True` is intended for local development only.

## Database Initialization

SQLite is currently configured for local development. From the repository root, apply migrations and inspect their status with:

```bat
python web\manage.py migrate
python web\manage.py showmigrations
```

The Week 1 verification reported that **18 database migrations were successfully applied**.

## Running the Project

From the repository root, with the virtual environment active and `.env` configured:

```bat
python web\manage.py runserver
```

Open the local homepage at [http://127.0.0.1:8000/](http://127.0.0.1:8000/).

## Automated Testing

Run the application test suite from the repository root using Windows CMD:

```bat
cd web
python manage.py test apps.content apps.learners apps.orders apps.admin_web apps.payments apps.enquiries --verbosity 2
cd ..
```

**Verified Week 1 results:** 35 tests passed, 0 failures, 0 errors; execution time was 7.178 seconds. The Django system check reported no issues, and the development server started successfully.

| Application | Tests |
| --- | ---: |
| Content | 13 |
| Learners | 3 |
| Orders | 5 |
| Admin Web | 5 |
| Payments | 5 |
| Enquiries | 4 |
| **Total** | **35** |

Django's test runner creates and uses a separate temporary test database; these tests do not use the developer's local database for test records.

## Security and Access Control

- Django's secret key is loaded from an environment variable via the root `.env` file.
- `.gitignore` excludes `.env` and other local environment files, while allowing `.env.example`.
- The local SQLite database file and its journal files are excluded from Git.
- Virtual environments and Python cache files are excluded from Git.
- Orders and payments views require an authenticated Django user.
- The application dashboard requires an active staff user.
- Development media URLs are served by the URL configuration only when `DEBUG` is enabled.

These are project configuration and access-control measures, not a complete production security audit or certification.

## Frontend Design

The frontend uses a premium EdTech SaaS visual direction, with responsive layouts and a midnight navy, blue, violet and cyan palette. It includes light and dark modes, original SVG illustrations, shared template components and reusable CSS patterns. Keyboard focus, navigation controls and reduced-motion preferences are considered in the interface.

No formal accessibility certification has been performed.

## Current Limitations

- Customer registration and login are not implemented.
- Assignment order creation and processing are not implemented.
- Payment gateway integration and payment processing are not implemented.
- Contact enquiry submission is not implemented.
- Administrative CRUD functionality is not implemented.
- API functionality is not implemented; the API directories are reserved placeholders.
- The application is a development foundation, not a production-ready business platform.

## Potential Future Development

Subject to future company requirements and project milestones, development may include:

- Customer authentication and profile management.
- Assignment order management.
- Payment processing and related workflows.
- Contact enquiry management.
- Administrative CRUD functionality.
- API development.
- Production deployment.

## Developer Information

- **Developer:** Ronak Parmar
- **GitHub:** [mr-ronak](https://github.com/mr-ronak)
