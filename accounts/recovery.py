"""Private activation and verified-email reset primitives. No tokens in URLs or audit."""
import secrets
from datetime import timedelta

from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import PermissionDenied
from django.db import transaction
from django.utils import timezone
from django.utils.crypto import salted_hmac

from .access import lock_policy
from .models import AuthenticationChallenge, CriticalEvent, PasswordResetToken, User, UserSession


def digest(purpose, raw):
    return salted_hmac("accounts." + purpose, raw, algorithm="sha256").hexdigest()


def eligible(user, purpose):
    return (user and user.email and user.email_verified_at and (
        (purpose == "activate" and not user.is_active and not user.activated_at)
        or (purpose == "reset" and user.is_active and user.activated_at)))


@transaction.atomic
def send_private_token(*, user_id, purpose, deliver):
    """Internal trusted delivery adapter only. Never return the token to an HTTP caller."""
    policy = lock_policy()
    user = User.objects.select_for_update().filter(pk=user_id, school=policy.school).first()
    if not eligible(user, purpose):
        return
    now = timezone.now()
    PasswordResetToken.objects.filter(user=user, purpose=purpose, revoked_at=None, used_at=None).update(revoked_at=now)
    raw = secrets.token_urlsafe(32)
    ttl = timedelta(hours=24) if purpose == "activate" else timedelta(minutes=30)
    PasswordResetToken.objects.create(
        school=policy.school, user=user, purpose=purpose, token_hash=digest(purpose, raw),
        destination_digest=digest("destination", user.email), expires_at=now + ttl,
    )
    transaction.on_commit(lambda: deliver(user.email, purpose, raw))


@transaction.atomic
def redeem(*, purpose, token, password):
    if purpose not in ("activate", "reset") or not isinstance(token, str) or len(token) != 43:
        raise PermissionDenied
    policy = lock_policy()
    now = timezone.now()
    row = PasswordResetToken.objects.select_for_update().filter(
        school=policy.school, purpose=purpose, token_hash=digest(purpose, token), expires_at__gt=now,
        used_at=None, revoked_at=None,
    ).first()
    if not row:
        raise PermissionDenied
    user = User.objects.select_for_update().get(pk=row.user_id, school=policy.school)
    if not eligible(user, purpose) or row.destination_digest != digest("destination", user.email):
        raise PermissionDenied
    validate_password(password, user)
    user.set_password(password)
    user.password_changed_at = timezone.now()
    user.force_password_change = False
    if purpose == "activate":
        user.is_active, user.activated_at = True, user.password_changed_at
    user.save()
    row.used_at = user.password_changed_at
    row.save(update_fields=["used_at", "updated_at"])
    UserSession.objects.filter(user=user, revoked_at=None).update(revoked_at=now)
    AuthenticationChallenge.objects.filter(user=user, revoked_at=None, consumed_at=None).update(revoked_at=now)
    CriticalEvent.objects.create(school=policy.school, actor=user, module_code="M05",
                                 action=purpose, object_type="user", object_id=user.pk)
