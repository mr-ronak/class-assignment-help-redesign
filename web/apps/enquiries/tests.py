from django.test import SimpleTestCase
from django.urls import reverse


class ContactEnquiriesTests(SimpleTestCase):
    def test_anonymous_user_can_access_contact_page(self):
        response = self.client.get(reverse("enquiries:index"))

        self.assertEqual(response.status_code, 200)

    def test_contact_page_uses_expected_template_and_shared_layout(self):
        response = self.client.get(reverse("enquiries:index"))

        self.assertTemplateUsed(response, "enquiries/index.html")
        self.assertTemplateUsed(response, "base.html")
        self.assertTemplateUsed(response, "includes/navbar.html")
        self.assertTemplateUsed(response, "includes/footer.html")

    def test_contact_page_identifies_enquiry_placeholder(self):
        response = self.client.get(reverse("enquiries:index"))

        self.assertContains(response, "Enquiry module")
        self.assertContains(response, "Enquiry submission preview")
        self.assertContains(response, "submission is not available.")

    def test_contact_page_links_to_faq_and_homepage(self):
        response = self.client.get(reverse("enquiries:index"))

        self.assertContains(response, f'href="{reverse("content:home")}#faq"')
        self.assertContains(response, f'href="{reverse("content:home")}"')
