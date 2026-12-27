from urllib.parse import parse_qs, urlsplit

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class AdminDashboardAccessTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        user_model = get_user_model()
        cls.regular_user = user_model.objects.create_user(
            username="dashboard-regular-test",
            password="test-password",
        )
        cls.staff_user = user_model.objects.create_user(
            username="dashboard-staff-test",
            password="test-password",
            is_staff=True,
        )
        cls.superuser = user_model.objects.create_superuser(
            username="dashboard-superuser-test",
            email="dashboard-superuser@example.test",
            password="test-password",
        )

    def test_anonymous_user_is_redirected_to_django_admin_login(self):
        response = self.client.get(reverse("admin_web:index"))

        self.assertEqual(response.status_code, 302)
        redirect_url = urlsplit(response["Location"])
        self.assertEqual(redirect_url.path, reverse("admin:login"))
        self.assertEqual(
            parse_qs(redirect_url.query).get("next"),
            [reverse("admin_web:index")],
        )

    def test_authenticated_non_staff_user_cannot_access_dashboard(self):
        self.client.force_login(self.regular_user)

        response = self.client.get(reverse("admin_web:index"))

        self.assertEqual(response.status_code, 302)
        self.assertNotIn("Administration Overview", response.content.decode())

    def test_authenticated_staff_user_can_access_dashboard(self):
        self.client.force_login(self.staff_user)

        response = self.client.get(reverse("admin_web:index"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "admin_web/index.html")

    def test_authenticated_superuser_can_access_dashboard(self):
        self.client.force_login(self.superuser)

        response = self.client.get(reverse("admin_web:index"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "admin_web/index.html")

    def test_django_administration_route_is_available(self):
        response = self.client.get(reverse("admin:index"))

        self.assertEqual(response.status_code, 302)
        self.assertEqual(
            urlsplit(response["Location"]).path,
            reverse("admin:login"),
        )
