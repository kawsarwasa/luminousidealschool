from django.urls import path
from . import views

app_name = "website"
urlpatterns = [path("index.html", views.home, {"language":"en"}, name="index_en")]
for prefix, suffix, lang in (("", "", "bn"), ("en/", "_en", "en")):
    urlpatterns += [
        path(prefix, views.home, {"language":lang}, name="home"+suffix),
        path(prefix+"notices/", views.listing, {"language":lang,"kind":"notice"}, name="notices"+suffix),
        path(prefix+"events/", views.listing, {"language":lang,"kind":"event"}, name="events"+suffix),
        path(prefix+"pages/<str:slug>/", views.article, {"language":lang}, name="article"+suffix),
    ]
