from django.http import JsonResponse
from django.urls import include, path
from accounts import views as auth_views
from schools import views as school_views
from django.views.decorators.http import require_GET

@require_GET
def health(request):
    # Process liveness only, not database readiness.
    return JsonResponse({"status": "alive"})

urlpatterns = [
    path("login/", auth_views.login, name="login"),
    path("account/claim/", auth_views.claim, name="claim"),
    path("logout/", auth_views.logout, name="logout"),
    path("office/", school_views.office, name="office"),
    path("office/settings/<slug:page>/", school_views.settings_page, name="settings_page"),
    path("office/changes/<uuid:pk>/", school_views.change_detail, name="change_detail"),
    path("health/", health, name="health"),
    path("", include("website.urls")),
]
