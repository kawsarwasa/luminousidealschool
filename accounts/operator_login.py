"""Operator sign-in. Only the final transaction issues operator access."""
from base64 import b32encode
from datetime import timedelta
from ipaddress import ip_address
import secrets

from cryptography.fernet import InvalidToken
from django.core.exceptions import PermissionDenied
from django.db import transaction
from django.middleware.csrf import rotate_token
from django.utils import timezone

from .access import demo_password_users, lock_policy, school_grants, session_hash
from .mfa import _keyring, _matching_step, seal_totp_seed
from .models import (AuthenticationChallenge, CriticalEvent, LoginEvent, MfaCredential,
                     User, UserSession)
from .primary import _counts, _limit_marker, begin_password_verification, challenge_hash


def _challenge(policy, token, stage):
    now = timezone.now()
    challenge = AuthenticationChallenge.objects.select_for_update().filter(
        school_id=policy.school_id, context_hash=challenge_hash(token), purpose="login", stage=stage,
        authorization_revision=policy.authorization_revision, primary_verified_at__isnull=False,
        expires_at__gt=now, mfa_expires_at__gt=now, consumed_at=None, revoked_at=None,
    ).first()
    if not challenge:
        raise PermissionDenied
    user = User.objects.select_for_update().get(school_id=policy.school_id, pk=challenge.user_id)
    if user.password_changed_at and user.password_changed_at >= challenge.primary_verified_at:
        raise PermissionDenied
    grants = school_grants(user, policy)
    return challenge, user, grants


def _issue_session(request, challenge, user, policy, factor, peer, now):
    challenge.consumed_at, challenge.stage = now, "consumed"
    challenge.save(update_fields=["consumed_at", "stage", "updated_at"])
    request.session.flush()
    request.session.create()
    request.session["operator"] = True
    request.session.set_expiry(43200)
    rotate_token(request)
    UserSession.objects.create(
        school=user.school, user=user, session_key_hash=session_hash(request.session.session_key),
        authenticated_at=now, last_activity_at=now, expires_at=now + timedelta(hours=12),
        verified_security_revision=policy.authorization_revision, mfa_credential=factor,
        mfa_verified_at=now if factor is not None else None, last_reverified_at=now,
    )
    user.last_login = now
    user.save(update_fields=["last_login", "updated_at"])
    LoginEvent.objects.create(school=user.school, user=user, event_type="login", occurred_at=now,
                              ip_address=peer, outcome="verified")


def start(request, username, password):
    """Return a setup key and an optional immediate destination for the local demo."""
    token = begin_password_verification(username=username, password=password, peer_address=request.META["REMOTE_ADDR"])
    setup_key = None
    with transaction.atomic():
        policy = lock_policy()
        challenge, user, grants = _challenge(policy, token, "primary_verified")
        demo_ids = demo_password_users(request)
        if demo_ids:
            if user.pk not in demo_ids or user.mfa_required:
                raise PermissionDenied
            _issue_session(request, challenge, user, policy, None, request.META["REMOTE_ADDR"], timezone.now())
            return None, "dashboard" if "M03:dashboard_overview" in grants else "office"
        factors = MfaCredential.objects.select_for_update().filter(school=user.school, user=user)
        active = list(factors.filter(status="active")[:2])
        if len(active) == 1:
            factor = active[0]
            challenge.stage = "operator_totp"
        elif not active and not factors.filter(verified_at__isnull=False).exists():
            # First enrollment only. A previously verified factor requires verified recovery.
            factors.filter(status="pending").update(status="revoked", revoked_at=timezone.now())
            factor = MfaCredential(school=user.school, user=user)
            seed = secrets.token_bytes(20)
            factor.credential_reference = seal_totp_seed(factor, seed)
            factor.save()
            challenge.stage = "operator_setup"
            setup_key = b32encode(seed).decode("ascii")
        else:
            raise PermissionDenied
        challenge.save(update_fields=["stage", "updated_at"])
        # Bind the factor selection and the restricted challenge to the server session.
        request.session.cycle_key()
        request.session["operator_challenge"] = _keyring().encrypt(
            f"{token}:{factor.pk}:{challenge.stage}".encode()).decode("ascii")
        request.session.set_expiry(300)
    return setup_key, None


def finish(request, code):
    try:
        peer = str(ip_address(request.META["REMOTE_ADDR"]))
        capsule = request.session["operator_challenge"]
        token, factor_id, stage = _keyring().decrypt(capsule.encode()).decode().split(":")
    except (KeyError, ValueError, InvalidToken):
        raise PermissionDenied from None
    with transaction.atomic():
        policy = lock_policy()
        challenge, user, grants = _challenge(policy, token, stage)
        enrolling = stage == "operator_setup"
        factor = MfaCredential.objects.select_for_update().filter(
            school_id=policy.school_id, user=user, pk=factor_id,
            status="pending" if enrolling else "active", revoked_at=None,
        ).first()
        if not factor or (enrolling and MfaCredential.objects.filter(user=user, verified_at__isnull=False).exists()):
            raise PermissionDenied
        now = timezone.now()
        counts = _counts(policy.school, user, peer, now, event_type="totp")
        step = _matching_step(factor, code, now)
        LoginEvent.objects.create(
            school=policy.school, user=user, event_type="totp", occurred_at=now, ip_address=peer,
            outcome="verified" if step is not None else "denied",
            reason_code=None if step is not None else _limit_marker(*counts),
        )
        if step is not None:
            if enrolling:
                factor.status, factor.verified_at = "active", now
                CriticalEvent.objects.create(school=user.school, actor=user, module_code="M05", action="enroll_totp",
                                             object_type="mfa_credential", object_id=factor.pk)
            factor.last_accepted_step = step
            factor.save()
            _issue_session(request, challenge, user, policy, factor, peer, now)
    if step is None:
        raise PermissionDenied
    return "M03:dashboard_overview" in grants


@transaction.atomic
def end(request):
    if request.session.session_key:
        UserSession.objects.filter(session_key_hash=session_hash(request.session.session_key),
                                   revoked_at=None).update(revoked_at=timezone.now())
    request.session.flush()
