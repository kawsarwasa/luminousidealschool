from django.shortcuts import render
from django.urls import reverse
from django.utils import translation
from django.views.decorators.http import require_safe

from .home_copy import HOME_COPY, NAVIGATION


@require_safe
def home(request, language="bn"):
    labels = HOME_COPY[language]
    english = language == "en"
    with translation.override(language):
        response = render(request, "website/home.html", {
            "language": language,
            "labels": labels,
            "navigation": [(anchor, labels[key]) for anchor, key in NAVIGATION],
            "home_url": reverse("website:home_en" if english else "website:home"),
            "alternate_url": reverse("website:home" if english else "website:home_en"),
            "alternate_language": "bn" if english else "en",
            "alternate_label": "বাংলা" if english else "English",
        })
    response.headers["Content-Language"] = language
    return response
