"""School operator access. Never convert scoped teaching grants into school grants."""
from datetime import timedelta
from functools import wraps

from django.conf import settings
from django.core.exceptions import PermissionDenied
from django.db import connection, transaction
from django.db.models import F, Q
from django.utils import timezone
from django.utils.crypto import salted_hmac
from django.views.decorators.cache import never_cache

from schools.context import deployed_school
from .models import RolePermission, SchoolSecurityPolicy, User, UserSession
from .review import reviewed_actions


def lock_policy():
    policy = SchoolSecurityPolicy.objects.select_for_update().filter(school=deployed_school()).first()
    if policy is None:
        raise PermissionDenied
    return policy


def school_grants(user, policy):
    if (not user.is_active or not user.activated_at or user.force_password_change
            or user.user_type != User.Identity.UNLINKED_ADMIN or user.school_id != policy.school_id
            or not user.has_usable_password()):
        raise PermissionDenied
    approved = reviewed_actions(policy)
    paths = RolePermission.objects.filter(
        school_id=policy.school_id, role__school_id=policy.school_id, role__retired_at=None,
        role__userrole__school_id=policy.school_id, role__userrole__user=user,
        permission__is_enabled=True, permission__scope_kind="school",
    ).values_list("permission__module_code", "permission__action_code", "permission__requires_privileged_mfa")
    grants = set()
    for module, action, privileged in paths:
        key = f"{module}:{action}"
        if approved.get(key) == ("school", privileged):
            grants.add(key)
    if not grants:
        raise PermissionDenied
    return frozenset(grants)


def session_hash(key):
    if not key:
        raise PermissionDenied
    return salted_hmac("accounts.operator", key, algorithm="sha256").hexdigest()


def require(request, *actions, critical=False):
    if not actions or not set(actions).issubset(request.grants):
        raise PermissionDenied
    if critical and request.operator_session.last_reverified_at <= timezone.now() - timedelta(minutes=5):
        raise PermissionDenied


def demo_password_users(request):
    """Only demo.py supplies the IDs of its newly created, disposable users."""
    db = connection.settings_dict
    if (settings.DEBUG and getattr(settings, "DEMO_MODE", False)
            and request.META.get("REMOTE_ADDR") in ("127.0.0.1", "::1")
            and db["HOST"] in ("127.0.0.1", "::1")
            and db["NAME"].startswith("luminous_demo_")
            and db["NAME"] == getattr(settings, "DEMO_PASSWORD_DATABASE", None)):
        return getattr(settings, "DEMO_PASSWORD_USERS", ())
    return ()


def session_proof(request):
    demo_ids = demo_password_users(request)
    if demo_ids:
        return Q(user_id__in=demo_ids, user__mfa_required=False,
                 mfa_credential__isnull=True, mfa_verified_at__isnull=True)
    return Q(mfa_credential__school_id=F("school_id"), mfa_credential__user_id=F("user_id"),
             mfa_credential__status="active", mfa_credential__revoked_at=None, mfa_verified_at__isnull=False)


def operator(view):
    """Hold the policy lock through the owner's transaction, including any write."""
    @wraps(view)
    @never_cache
    @transaction.atomic
    def wrapped(request, *args, **kwargs):
        if request.session.get("operator") is not True:
            raise PermissionDenied
        policy = lock_policy()
        now = timezone.now()
        session = UserSession.objects.select_for_update(of=("self",)).filter(
            session_proof(request),
            school_id=policy.school_id, session_key_hash=session_hash(request.session.session_key),
            expires_at__gt=now, revoked_at=None, last_activity_at__gt=now - timedelta(minutes=30),
            authenticated_at__gt=now - timedelta(hours=12), verified_security_revision=policy.authorization_revision,
            last_reverified_at__isnull=False,
        ).first()
        if not session:
            raise PermissionDenied
        user = User.objects.select_for_update().get(pk=session.user_id, school_id=policy.school_id)
        if user.password_changed_at and user.password_changed_at >= session.authenticated_at:
            raise PermissionDenied
        request.grants = school_grants(user, policy)
        request.user, request.school, request.operator_session = user, policy.school, session
        session.last_activity_at = now
        session.save(update_fields=["last_activity_at", "updated_at"])
        return view(request, *args, **kwargs)
    return wrapped
