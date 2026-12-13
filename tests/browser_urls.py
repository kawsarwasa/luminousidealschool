"""Local browser fixtures. Never include this URLconf in the application URLconf."""
from django.conf import settings
from django.http import FileResponse
from django.shortcuts import render
from django.urls import path
from django.contrib.staticfiles.urls import staticfiles_urlpatterns

from luminousidealschool.urls import urlpatterns as application_urls


def reference(request, filename):
    return FileResponse((settings.BASE_DIR / filename).open("rb"), content_type="text/html")


def asset(request, filename):
    allowed = {"school-logo.svg": "image/svg+xml", "home-hero.webp": "image/webp", "home-photos.webp": "image/webp"}
    return FileResponse((settings.BASE_DIR / "assets" / filename).open("rb"), content_type=allowed[filename])


urlpatterns = list(application_urls) + [
    path("_fixture/backoffice/", lambda request: render(request, "backoffice/base.html")),
    *[path("_reference/" + filename, reference, {"filename": filename}) for filename in ("index.html", "dashboard.html")],
    *[path("_reference/assets/" + filename, asset, {"filename": filename}) for filename in ("school-logo.svg", "home-hero.webp", "home-photos.webp")],
] + staticfiles_urlpatterns()
