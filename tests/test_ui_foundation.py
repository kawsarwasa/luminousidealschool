import re
from pathlib import Path

from django.conf import settings
from django.contrib.staticfiles import finders
from django.template.loader import render_to_string
from django.test import SimpleTestCase, override_settings
from django.urls import reverse


@override_settings(SECURE_SSL_REDIRECT=False)
class BaseLayoutTests(SimpleTestCase):
    def test_public_languages_and_navigation(self):
        for route, lang, title in (("home", "bn", "নোটিশ বোর্ড"), ("home_en", "en", "Notice Board")):
            with self.subTest(language=lang):
                response = self.client.get(reverse("website:" + route))
                self.assertContains(response, title)
                self.assertEqual(response.headers["Content-Language"], lang)
                html = response.content.decode()
                ids = set(re.findall(r' id="([^"]+)"', html))
                for anchor in re.findall(r'href="[^"]*#([^"]+)"', html):
                    self.assertIn(anchor, ids)
                for sample in ("Campus Road", "2,000+", "Admissions Open", "Student A", "2027", "dashboard.html"):
                    self.assertNotIn(sample, html)
                self.assertNotContains(response, "data-demo")
                for name in ("school-logo.svg", "home-hero.webp", "home-photos.webp"):
                    self.assertContains(response, "/static/" + name)
                self.assertEqual(self.client.post(reverse("website:" + route)).status_code, 405)

    def test_reference_stylesheets_and_assets(self):
        for reference, stylesheet in (("index.html", "website/home.css"), ("dashboard.html", "admin/dashboard.css")):
            source = (settings.BASE_DIR / reference).read_text(encoding="utf-8")
            css = re.search(r"<style>(.*?)</style>", source, re.S).group(1).strip()
            self.assertEqual(Path(finders.find(stylesheet)).read_text(encoding="utf-8").strip(), css)
        for name in ("school-logo.svg", "home-hero.webp", "home-photos.webp"):
            self.assertEqual(Path(finders.find(name)), settings.BASE_DIR / "assets" / name)

    def test_backoffice_layout_contains_no_records_and_requires_login(self):
        html = render_to_string("backoffice/base.html")
        self.assertIn('class="sidebar"', html)
        self.assertIn('class="topbar"', html)
        for marker in ("data-demo", "Student A", "1,248", "Jan 2027", "Admin preview"):
            self.assertNotIn(marker, html)
        for path in ("/dashboard/", "/dashboard.html"):
            self.assertRedirects(self.client.get(path), "/login/")
