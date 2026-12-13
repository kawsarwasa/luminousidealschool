from django.http import JsonResponse
from django.urls import path
from django.views.decorators.http import require_GET

@require_GET
def health(request):
    # Process liveness only, not database readiness.
    return JsonResponse({"status": "alive"})

urlpatterns = [path("health/", health, name="health")]
