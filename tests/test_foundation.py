from django.test import SimpleTestCase, override_settings

@override_settings(SECURE_SSL_REDIRECT=False)
class FoundationTests(SimpleTestCase):
    def test_liveness(self):
        response = self.client.get("/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "alive"})

    def test_post_rejected(self):
        self.assertEqual(self.client.post("/health/").status_code, 405)

    def test_dashboard_not_exposed(self):
        self.assertEqual(self.client.get("/dashboard.html").status_code, 404)
