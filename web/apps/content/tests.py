from django.apps import apps
from django.conf import settings
from django.contrib.staticfiles import finders
from django.template import loader
from django.test import SimpleTestCase
from django.urls import reverse


class ProjectConfigurationTests(SimpleTestCase):
    def test_all_custom_applications_are_registered(self):
        expected_apps = {
            "content": "apps.content",
            "learners": "apps.learners",
            "orders": "apps.orders",
            "admin_web": "apps.admin_web",
            "payments": "apps.payments",
            "enquiries": "apps.enquiries",
        }

        for label, app_name in expected_apps.items():
            with self.subTest(app=label):
                self.assertEqual(apps.get_app_config(label).name, app_name)

    def test_all_existing_named_urls_resolve_to_expected_paths(self):
        expected_paths = {
            "content:home": "/",
            "learners:index": "/accounts/",
            "orders:index": "/orders/",
            "admin_web:index": "/dashboard/",
            "payments:index": "/payments/",
            "enquiries:index": "/contact/",
            "admin:index": "/admin/",
        }

        for url_name, expected_path in expected_paths.items():
            with self.subTest(url_name=url_name):
                self.assertEqual(reverse(url_name), expected_path)

    def test_template_directory_is_configured(self):
        template_config = settings.TEMPLATES[0]

        self.assertEqual(template_config["DIRS"], [settings.BASE_DIR / "templates"])
        self.assertTrue(template_config["APP_DIRS"])

    def test_static_and_media_urls_and_roots_are_configured(self):
        self.assertEqual(settings.STATIC_URL, "/static/")
        self.assertEqual(settings.MEDIA_URL, "/media/")
        self.assertEqual(
            settings.STATICFILES_DIRS,
            [settings.BASE_DIR / "static"],
        )
        self.assertEqual(
            settings.STATIC_ROOT,
            settings.BASE_DIR / "staticfiles",
        )
        self.assertEqual(
            settings.MEDIA_ROOT,
            settings.BASE_DIR / "media",
        )

    def test_all_required_html_templates_can_be_loaded(self):
        required_templates = (
            "base.html",
            "includes/navbar.html",
            "includes/footer.html",
            "content/home.html",
            "learners/index.html",
            "orders/index.html",
            "admin_web/index.html",
            "payments/index.html",
            "enquiries/index.html",
        )

        for template_name in required_templates:
            with self.subTest(template=template_name):
                self.assertIsNotNone(loader.get_template(template_name))

    def test_required_static_assets_exist(self):
        for asset_path in (
            "css/style.css",
            "js/main.js",
            "images/favicon.svg",
        ):
            with self.subTest(asset=asset_path):
                self.assertIsNotNone(finders.find(asset_path))


class HomepageTests(SimpleTestCase):
    def test_homepage_returns_success(self):
        response = self.client.get(reverse("content:home"))

        self.assertEqual(response.status_code, 200)

    def test_homepage_uses_content_template_and_shared_layout(self):
        response = self.client.get(reverse("content:home"))

        self.assertTemplateUsed(response, "content/home.html")
        self.assertTemplateUsed(response, "base.html")
        self.assertTemplateUsed(response, "includes/navbar.html")
        self.assertTemplateUsed(response, "includes/footer.html")

    def test_homepage_renders_expected_title_and_heading(self):
        response = self.client.get(reverse("content:home"))

        self.assertContains(response, "Class Assignment Help — Academic Support Platform")
        self.assertContains(response, "Learn Smarter.")
        self.assertContains(response, "Platform under development")

    def test_homepage_includes_local_stylesheet_and_script(self):
        response = self.client.get(reverse("content:home"))

        self.assertContains(response, "/static/css/style.css")
        self.assertContains(response, "/static/js/main.js")

    def test_homepage_navigation_uses_existing_named_routes(self):
        response = self.client.get(reverse("content:home"))

        for url_name in (
            "content:home",
            "learners:index",
            "orders:index",
            "payments:index",
            "enquiries:index",
        ):
            with self.subTest(url_name=url_name):
                self.assertContains(response, f'href="{reverse(url_name)}"')


class ErrorHandlingTests(SimpleTestCase):
    def test_nonexistent_url_returns_not_found(self):
        response = self.client.get("/this-route-does-not-exist/")

        self.assertEqual(response.status_code, 404)

    def test_public_pages_render_without_server_errors(self):
        for url_name in (
            "content:home",
            "learners:index",
            "enquiries:index",
        ):
            with self.subTest(url_name=url_name):
                response = self.client.get(reverse(url_name))
                self.assertEqual(response.status_code, 200)
