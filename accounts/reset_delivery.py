"""Verified self-service recovery with an asynchronous, leased mail delivery."""
from base64 import urlsafe_b64encode
from datetime import timedelta
from ipaddress import ip_address
import uuid

from django.db import transaction
from django.db.models import Q
from django.utils import timezone
from django.utils.crypto import salted_hmac

from schools.context import deployed_school
from schools.models import EventDelivery, OutboxEvent
from .access import lock_policy
from .delivery import deliver
from .models import LoginEvent, PasswordResetToken, User
from .recovery import digest, eligible


CONSUMER = "M05.verified_reset_mail"


def _code(row):
    # A retry sends the same secret. Neither queue nor token table contains the bearer value.
    signature = salted_hmac("accounts.reset_delivery", f"{row.pk}:{row.user_id}:{row.school_id}",
                            algorithm="sha256").digest()
    return urlsafe_b64encode(signature).decode().rstrip("=")


@transaction.atomic
def request_reset(username, peer):
    school = lock_policy().school
    peer = str(ip_address(peer))
    now = timezone.now()
    since = now - timedelta(minutes=15)
    recent = LoginEvent.objects.filter(school=school, event_type="recovery", occurred_at__gt=since)
    if recent.filter(ip_address=peer).count() >= 5:
        return
    user = User.objects.filter(school=school, username__iexact=User.normalize_username(username).strip()).first()
    allowed = eligible(user, "reset") and not recent.filter(user=user, outcome="queued").exists()
    LoginEvent.objects.create(school=school, user=user, event_type="recovery", occurred_at=now, ip_address=peer,
                              outcome="queued" if allowed else "denied")
    if not allowed:
        return
    PasswordResetToken.objects.filter(user=user, purpose="reset", used_at=None, revoked_at=None).update(revoked_at=now)
    row = PasswordResetToken(school=school, user=user, purpose="reset", expires_at=now+timedelta(minutes=30),
                             destination_digest=digest("destination", user.email))
    row.token_hash = digest("reset", _code(row))
    row.save()
    event = OutboxEvent.objects.create(school=school, source_module="M05", event_type="UserCredentialSecurityChanged",
        entity_type="password_reset_tokens", entity_id=row.pk, changed_fields=["reset_requested"])
    EventDelivery.objects.create(school=school, event=event, consumer_code=CONSUMER)


@transaction.atomic
def claim():
    now = timezone.now()
    school = deployed_school()
    task = EventDelivery.objects.select_for_update(skip_locked=True).filter(
        Q(status="pending") | Q(status="retry", next_retry_at__lte=now) | Q(status="processing", lease_until__lte=now),
        school=school, event__school=school, consumer_code=CONSUMER, event__source_module="M05",
        event__entity_type="password_reset_tokens", event__event_type="UserCredentialSecurityChanged",
    ).order_by("created_at").first()
    if task:
        task.status, task.lease_token, task.lease_until = "processing", uuid.uuid4(), now + timedelta(minutes=2)
        task.attempt_count += 1
        task.save()
    return task


def dispatch_one():
    task = claim()
    if not task:
        return False
    row = PasswordResetToken.objects.select_related("user").filter(
        pk=task.event.entity_id, school_id=task.school_id, user__school_id=task.school_id,
        purpose="reset", used_at=None, revoked_at=None, expires_at__gt=timezone.now()).first()
    changes = {"status": "processed", "processed_at": timezone.now(), "last_error_code": None, "next_retry_at": None}
    if (row and eligible(row.user, "reset") and row.destination_digest == digest("destination", row.user.email)
            and row.token_hash == digest("reset", _code(row))):
        try:
            deliver(row.user.email, "reset", _code(row))
        except Exception:
            # Transport exceptions may contain private addresses or message data.
            retry = timezone.now() + timedelta(minutes=2 ** min(task.attempt_count - 1, 4))
            again = retry < row.expires_at and task.attempt_count < 5
            changes.update(status="retry" if again else "failed", processed_at=None,
                           next_retry_at=retry if again else None, last_error_code="transport_failure")
    EventDelivery.objects.filter(pk=task.pk, school_id=task.school_id, lease_token=task.lease_token,
                                 status="processing", lease_until__gt=timezone.now()).update(
        **changes, lease_token=None, lease_until=None, updated_at=timezone.now())
    return True
