from django.core.exceptions import ImproperlyConfigured, PermissionDenied, ValidationError
from django.shortcuts import redirect, render
from django.views.decorators.cache import never_cache
from django.views.decorators.debug import sensitive_post_parameters
from django.views.decorators.http import require_http_methods, require_POST

from . import operator_login
from .recovery import redeem


@never_cache
@sensitive_post_parameters()
@require_http_methods(["GET", "POST"])
def login(request):
    if request.method == "POST" and request.session.get("operator"):
        operator_login.end(request)
    context = {}
    if request.method == "POST":
        try:
            if request.POST.get("stage") == "verify":
                operator_login.finish(request, request.POST.get("code"))
                return redirect("office")
            key = operator_login.start(request, request.POST.get("username"), request.POST.get("password"))
            context.update(verify=True, setup_key=key)
        except (PermissionDenied, ImproperlyConfigured):
            context.update(error="যাচাই করা যায়নি। তথ্য পরীক্ষা করে আবার চেষ্টা করুন।",
                           verify=request.POST.get("stage") == "verify" and "operator_challenge" in request.session)
    return render(request, "accounts/login.html", context)


@never_cache
@sensitive_post_parameters()
@require_http_methods(["GET", "POST"])
def claim(request):
    error = None
    if request.method == "POST":
        try:
            if request.POST.get("password") != request.POST.get("confirm") or not request.POST.get("password"):
                raise PermissionDenied
            redeem(purpose=request.POST.get("purpose"), token=request.POST.get("token"),
                   password=request.POST["password"])
            operator_login.end(request)
            return redirect("login")
        except (PermissionDenied, ValidationError):
            error = "কোড ও পাসওয়ার্ড যাচাই করুন। পাসওয়ার্ড ১৫ থেকে ১২৮ অক্ষরের হতে হবে।"
    return render(request, "accounts/login.html", {"claim": True, "error": error})


@never_cache
@require_POST
def logout(request):
    operator_login.end(request)
    return redirect("login")


@never_cache
@sensitive_post_parameters()
@require_http_methods(["GET", "POST"])
def forgot(request):
    from .delivery import verify_channel
    from .reset_delivery import request_reset

    sent = request.method == "POST"
    if sent:
        try:
            verify_channel()
            username = request.POST.get("username", "")
            if 0 < len(username) <= 150:
                request_reset(username, request.META.get("REMOTE_ADDR"))
        except (ImproperlyConfigured, PermissionDenied, ValueError):
            pass
    return render(request, "accounts/login.html", {"forgot": True, "sent": sent})
