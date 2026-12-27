from django.test import SimpleTestCase
from django.urls import reverse


class CustomerAccountsTests(SimpleTestCase):
    def test_anonymous_user_can_access_account_page(self):
        response = self.client.get(reverse("learners:index"))

        self.assertEqual(response.status_code, 200)

    def test_account_page_uses_expected_template(self):
        response = self.client.get(reverse("learners:index"))

        self.assertTemplateUsed(response, "learners/index.html")

    def test_account_page_explains_initialization_status(self):
        response = self.client.get(reverse("learners:index"))

        self.assertContains(response, "My Account")
        self.assertContains(response, "Authentication is not available in this milestone.")
        self.assertContains(response, "Account functionality is planned for a future milestone.")
