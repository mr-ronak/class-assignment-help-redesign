from urllib.parse import parse_qs, urlsplit

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class PaymentManagementAccessTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        user_model = get_user_model()
        cls.regular_user = user_model.objects.create_user(
            username="payments-regular-test",
            password="test-password",
        )
        cls.staff_user = user_model.objects.create_user(
            username="payments-staff-test",
            password="test-password",
            is_staff=True,
        )

    def test_anonymous_user_is_redirected_to_accounts_with_next_parameter(self):
        response = self.client.get(reverse("payments:index"))

        self.assertEqual(response.status_code, 302)
        redirect_url = urlsplit(response["Location"])
        self.assertEqual(redirect_url.path, reverse("learners:index"))
        self.assertEqual(
            parse_qs(redirect_url.query).get("next"),
            [reverse("payments:index")],
        )

    def test_anonymous_redirect_does_not_expose_payment_page(self):
        response = self.client.get(reverse("payments:index"))

        self.assertNotIn(
            "Payment Management",
            response.content.decode(),
        )

    def test_authenticated_regular_user_can_access_payments(self):
        self.client.force_login(self.regular_user)

        response = self.client.get(reverse("payments:index"))

        self.assertEqual(response.status_code, 200)

    def test_authenticated_staff_user_can_access_payments(self):
        self.client.force_login(self.staff_user)

        response = self.client.get(reverse("payments:index"))

        self.assertEqual(response.status_code, 200)

    def test_authorized_payment_request_uses_expected_template(self):
        self.client.force_login(self.regular_user)

        response = self.client.get(reverse("payments:index"))

        self.assertTemplateUsed(response, "payments/index.html")
