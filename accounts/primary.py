"""First-factor verification issues a limited challenge and never a Django session."""
from datetime import timedelta
from ipaddress import ip_address
import secrets

from django.contrib.auth.hashers import check_password, make_password
from django.core.exceptions import PermissionDenied
from django.db import transaction
from django.utils import timezone
from django.utils.crypto import salted_hmac

from schools.context import deployed_school
from .models import AuthenticationChallenge, LoginEvent, SchoolSecurityPolicy, User


def challenge_hash(token):
    return salted_hmac("accounts.partial-auth", token, algorithm="sha256").hexdigest()


def _failure_count(events, scope, now):
    """Return failures since the last success or cooldown. Raise during a cooldown."""
    latest = events.order_by("-occurred_at", "-pk").values_list("outcome", "reason_code", "occurred_at")[:5]
    count = 0
    for outcome, marker, at in latest:
        if outcome == "verified":
            break
        if marker in (scope, "both"):
            if now < at + timedelta(minutes=15):
                raise PermissionDenied
            break
        count += 1
    return count


def _counts(school, user, peer, now, event_type="password"):
    events = LoginEvent.objects.filter(school=school, event_type=event_type)
    source_count = _failure_count(events.filter(ip_address=peer), "source", now)
    account_count = _failure_count(events.filter(user=user), "account", now) if user else 0
    return source_count, account_count


def _limit_marker(source_count, account_count):
    if source_count >= 4 and account_count >= 4:
        return "both"
    if account_count >= 4:
        return "account"
    if source_count >= 4:
        return "source"
    return None


def begin_password_verification(*, username, password, peer_address):
    """peer_address must come from the transport, never from an untrusted request header."""
    school = deployed_school()
    try:
        peer = str(ip_address(peer_address))
    except ValueError:
        raise PermissionDenied from None
    if not isinstance(username, str) or not isinstance(password, str):
        raise PermissionDenied
    username = User.normalize_username(username).strip()
    # Bound request work separately from the policy for newly chosen passwords.
    if len(username) > 150 or len(password) > 4096:
        raise PermissionDenied

    if not SchoolSecurityPolicy.objects.filter(school=school).exists():
        raise PermissionDenied
    candidates = User.objects.filter(school=school, username__iexact=username)
    candidate = candidates.first()
    _counts(school, candidate, peer, timezone.now())
    if candidate is not None and candidate.has_usable_password():
        valid = check_password(password, candidate.password)
    else:
        make_password(password)
        valid = False

    token = None
    with transaction.atomic():
        # The expensive hash runs outside this lock. Revalidate identity and hash
        # before committing a decision or advancing a shared failure counter.
        policy = SchoolSecurityPolicy.objects.select_for_update().filter(school=school).first()
        if policy is None:
            raise PermissionDenied
        user = candidates.select_for_update().first()
        now = timezone.now()
        counts = _counts(school, user, peer, now)
        eligible = (valid and user is not None and candidate is not None and user.pk == candidate.pk
                    and user.password == candidate.password and user.is_active and user.activated_at is not None)
        LoginEvent.objects.create(
            school=school, user=user, event_type="password", outcome="verified" if eligible else "denied",
            occurred_at=now, ip_address=peer, reason_code=None if eligible else _limit_marker(*counts),
        )
        if eligible:
            token = secrets.token_urlsafe(32)
            AuthenticationChallenge.objects.create(
                school=school, user=user, context_hash=challenge_hash(token), purpose="login",
                stage="primary_verified", authorization_revision=policy.authorization_revision,
                primary_verified_at=now, expires_at=now + timedelta(minutes=10),
                mfa_expires_at=now + timedelta(minutes=5),
            )
    if token is None:
        # Leave the transaction first so denied attempts survive.
        raise PermissionDenied
    return token
