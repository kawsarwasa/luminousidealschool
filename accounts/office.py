"""M05 operator screens. A role label never changes effective grants."""
from datetime import timedelta

from django import forms
from django.contrib import messages
from django.core.exceptions import PermissionDenied, ValidationError
from django.core.paginator import Paginator
from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_http_methods

from schools.models import OutboxEvent
from schools.navigation import ACCOUNT_PAGES, menu
from .access import operator, require, session_proof
from .models import CriticalEvent, LoginEvent, Permission, Role, User, UserSession


class RoleForm(forms.ModelForm):
    class Meta:
        model = Role
        fields = ("name", "description")
        labels = {"name": "রোলের নাম", "description": "বিবরণ"}
        widgets = {"description": forms.Textarea(attrs={"rows": 2})}


def trace(request, action, obj, event, fields, reason=""):
    CriticalEvent.objects.create(school=request.school, actor=request.user, module_code="M05", action=action,
        object_type=obj._meta.db_table, object_id=obj.pk, change_summary={"fields": fields, "reason": reason})
    OutboxEvent.objects.create(school=request.school, actor=request.user, source_module="M05", event_type=event,
        entity_type=obj._meta.db_table, entity_id=obj.pk, changed_fields=fields)


def confirmation(request):
    reason = request.POST.get("reason", "").strip()
    if request.POST.get("confirm") != "yes" or not 1 <= len(reason) <= 1000:
        raise ValidationError("কারণ লিখে সিদ্ধান্ত নিশ্চিত করুন।")
    return reason


def write_role(request, role, form):
    action = request.POST.get("action")
    if role and request.POST.get("revision") != role.updated_at.isoformat():
        raise ValidationError("এই রোলের তথ্য বদলেছে। আবার খুলুন।")
    if action == "retire" and role:
        require(request, "M05:remove_role", critical=True)
        reason = confirmation(request)
        if role.userrole_set.exists() or role.rolepermission_set.exists():
            raise ValidationError("ব্যবহারকারী বা পারমিশনের সঙ্গে যুক্ত রোল বন্ধ করা যাবে না।")
        role.retired_at = timezone.now()
        role.save()
        trace(request, "remove_role", role, "RoleDefinitionChanged", ["retired_at"], reason)
    elif action == "save":
        verb = "edit_role" if role else "create_role"
        require(request, "M05:" + verb, critical=True)
        if not form.is_valid():
            return False
        obj = form.save()
        trace(request, verb, obj, "RoleDefinitionChanged", form.changed_data)
    else:
        raise PermissionDenied
    return True


def active_sessions(request):
    school = request.school
    now = timezone.now()
    return UserSession.objects.filter(session_proof(request), school=school, user__school=school, user__is_active=True, revoked_at=None,
        expires_at__gt=now, last_activity_at__gt=now-timedelta(minutes=30), last_reverified_at__isnull=False,
        verified_security_revision=school.schoolsecuritypolicy_set.get().authorization_revision)


@require_http_methods(["GET", "POST"])
@operator
def directory(request, page):
    if page not in ACCOUNT_PAGES:
        raise PermissionDenied
    title, grant = ACCOUNT_PAGES[page]
    require(request, "M05:" + grant)
    school = request.school
    search = request.GET.get("q", "").strip()[:150]
    ctx = dict(title=title, page=page, menu=menu(request), grants=request.grants, query=search)
    if request.method == "POST" and page not in ("roles", "sessions"):
        raise PermissionDenied
    if page == "roles":
        source = Role.objects.filter(school=school, retired_at=None)
        if request.GET.get("role"):
            try:
                ctx["role"] = get_object_or_404(source.select_for_update(), pk=request.GET["role"])
            except ValidationError:
                raise PermissionDenied from None
        role = ctx.get("role")
        form = RoleForm(request.POST if request.method == "POST" else None, instance=role or Role(school=school))
        if ("M05:edit_role" if role else "M05:create_role") in request.grants:
            ctx["form"] = form
        if request.method == "POST":
            try:
                with transaction.atomic():
                    if write_role(request, role, form):
                        messages.success(request, "রোলের তথ্য সংরক্ষণ হয়েছে।")
                        return redirect("accounts_page", page="roles")
            except (ValidationError, IntegrityError) as exc:
                ctx["error"] = " ".join(exc.messages) if isinstance(exc, ValidationError) else "এই নামের রোল আগে থেকেই আছে।"
        rows = source.filter(name__icontains=search).order_by("name", "id")
    elif page == "users":
        rows = User.objects.filter(school=school, username__icontains=search).only(
            "username", "user_type", "is_active").order_by("username", "id")
    elif page == "permissions":
        rows = Permission.objects.filter(action_code__icontains=search, rolepermission__school=school).distinct().order_by(
            "module_code", "action_code")
    elif page == "logins":
        rows = LoginEvent.objects.filter(school=school, occurred_at__gte=timezone.now()-timedelta(days=30)).order_by(
            "-occurred_at", "id").select_related("user")
        if search:
            rows = rows.filter(user__username__icontains=search)
    else:
        rows = active_sessions(request)
        if request.method == "POST":
            require(request, "M05:revoke_authorized_session", critical=True)
            try:
                reason = confirmation(request)
                target = get_object_or_404(rows.select_for_update(of=("self",)), pk=request.POST.get("target"))
                if target.user_id == request.user.pk:
                    raise PermissionDenied
                target.revoked_at = timezone.now()
                target.save()
                trace(request, "revoke_authorized_session", target, "UserSessionRevoked", ["revoked_at"], reason)
                messages.success(request, "সেশন বন্ধ হয়েছে।")
                return redirect("accounts_page", page="sessions")
            except ValidationError:
                ctx["error"] = "সেশন ও কারণ যাচাই করে সিদ্ধান্ত নিশ্চিত করুন।"
        rows = rows.filter(user__username__icontains=search).select_related("user").order_by("-authenticated_at", "id")
    ctx["items"] = Paginator(rows, 25).get_page(request.GET.get("p"))
    return render(request, "accounts/directory.html", ctx)
