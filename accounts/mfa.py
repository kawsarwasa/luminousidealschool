"""Verify an enrolled authenticator inside a restricted password challenge."""
import hmac
from ipaddress import ip_address
from uuid import UUID

from cryptography.fernet import Fernet, InvalidToken, MultiFernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.twofactor.totp import TOTP
from django.conf import settings
from django.core.exceptions import ImproperlyConfigured, PermissionDenied
from django.db import transaction
from django.utils import timezone

from schools.context import deployed_school
from .models import AuthenticationChallenge, LoginEvent, MfaCredential, SchoolSecurityPolicy, User
from .primary import _counts, _limit_marker, challenge_hash


def _keyring():
    keys = settings.MFA_ENCRYPTION_KEYS
    if not keys:
        raise ImproperlyConfigured("MFA encryption keys are required.")
    try:
        return MultiFernet([Fernet(key) for key in keys])
    except (ValueError, TypeError):
        raise ImproperlyConfigured("Invalid MFA encryption key configuration.") from None


def _binding(credential):
    return credential.school_id.bytes + credential.user_id.bytes + credential.pk.bytes


def seal_totp_seed(credential, seed):
    """Store only an authenticated, identity-bound seed. The caller controls enrollment."""
    if len(seed) != 20:
        raise ValueError("TOTP enrollment requires a 160-bit random seed.")
    return _keyring().encrypt(_binding(credential) + seed).decode("ascii")


def _matching_step(credential, code, now):
    try:
        payload = _keyring().decrypt(credential.credential_reference.encode("ascii"))
    except (InvalidToken, UnicodeError):
        return None
    binding = _binding(credential)
    if len(payload) != len(binding) + 20 or not hmac.compare_digest(payload[:len(binding)], binding):
        return None
    if not isinstance(code, str) or len(code) != 6 or not code.isascii() or not code.isdecimal():
        return None
    totp = TOTP(payload[len(binding):], 6, hashes.SHA1(), 30)
    interval = int(now.timestamp()) // 30
    matches = [step for step in (interval - 1, interval, interval + 1)
               if hmac.compare_digest(totp.generate(step * 30), code.encode("ascii"))]
    if not matches:
        return None
    step = max(matches)
    if credential.last_accepted_step is not None and step <= credential.last_accepted_step:
        return None
    return step


def verify_enrolled_totp(*, token, code, credential_id, peer_address):
    school = deployed_school()
    try:
        peer = str(ip_address(peer_address))
        identity = UUID(str(credential_id))
    except ValueError:
        raise PermissionDenied from None
    if not isinstance(token, str) or len(token) != 43:
        raise PermissionDenied

    verified_id = None
    with transaction.atomic():
        policy = SchoolSecurityPolicy.objects.select_for_update().filter(school=school).first()
        if policy is None:
            raise PermissionDenied
        now = timezone.now()
        challenge = AuthenticationChallenge.objects.select_for_update().filter(
            school=school, context_hash=challenge_hash(token), purpose="login", stage="primary_verified",
            authorization_revision=policy.authorization_revision, primary_verified_at__isnull=False,
            expires_at__gt=now, mfa_expires_at__gt=now, consumed_at__isnull=True, revoked_at__isnull=True,
        ).first()
        if challenge is None:
            raise PermissionDenied
        user = User.objects.select_for_update().filter(
            pk=challenge.user_id, school=school, is_active=True, activated_at__isnull=False
        ).first()
        if (user is None or not user.has_usable_password()
                or (user.password_changed_at and user.password_changed_at >= challenge.primary_verified_at)):
            raise PermissionDenied
        counts = _counts(school, user, peer, now, event_type="totp")
        credential = MfaCredential.objects.select_for_update().filter(
            pk=identity, school=school, user=user, status="active", verified_at__isnull=False, revoked_at__isnull=True
        ).first()
        step = _matching_step(credential, code, now) if credential is not None else None
        LoginEvent.objects.create(
            school=school, user=user, event_type="totp", occurred_at=now, ip_address=peer,
            outcome="verified" if step is not None else "denied",
            reason_code=None if step is not None else _limit_marker(*counts),
        )
        if step is not None:
            credential.last_accepted_step = step
            credential.save(update_fields=["last_accepted_step", "updated_at"])
            challenge.consumed_at = now
            challenge.stage = "consumed"
            challenge.save(update_fields=["consumed_at", "stage", "updated_at"])
            verified_id = credential.pk
    if verified_id is None:
        raise PermissionDenied
    # Possession proof for the calling transaction; never a standalone portal credential.
    return verified_id
