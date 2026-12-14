from django.conf import settings
from django.db import models
from django.db.models import F, Q
from django.utils import timezone

from core.models import SchoolScopedModel


class CriticalEvent(SchoolScopedModel):
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, null=True)
    module_code = models.CharField(max_length=12)
    action = models.CharField(max_length=60)
    object_type = models.CharField(max_length=80)
    object_id = models.UUIDField()
    occurred_at = models.DateTimeField(default=timezone.now)
    change_summary = models.JSONField(null=True)

    class Meta:
        db_table = "critical_events"


class UserSession(SchoolScopedModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    session_key_hash = models.CharField(max_length=128, unique=True)
    expires_at = models.DateTimeField()
    revoked_at = models.DateTimeField(null=True)
    authenticated_at = models.DateTimeField()
    last_activity_at = models.DateTimeField()
    mfa_verified_at = models.DateTimeField(null=True)
    last_reverified_at = models.DateTimeField(null=True)
    verified_security_revision = models.PositiveBigIntegerField(null=True)
    mfa_credential = models.ForeignKey("accounts.MfaCredential", null=True, on_delete=models.PROTECT)
    device_label = models.CharField(max_length=120, null=True)
    browser_label = models.CharField(max_length=120, null=True)

    class Meta:
        db_table = "user_sessions"
        constraints = [
            models.CheckConstraint(condition=Q(expires_at__gt=F("authenticated_at"),
                                               last_activity_at__gte=F("authenticated_at")),
                                   name="valid_session_times"),
            models.CheckConstraint(condition=Q(mfa_credential__isnull=True, mfa_verified_at__isnull=True) |
                                   Q(mfa_credential__isnull=False, mfa_verified_at__isnull=False),
                                   name="session_has_factor_proof"),
        ]


class PasswordResetToken(SchoolScopedModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    token_hash = models.CharField(max_length=128, unique=True)
    expires_at = models.DateTimeField()
    used_at = models.DateTimeField(null=True)
    purpose = models.CharField(max_length=24)
    revoked_at = models.DateTimeField(null=True)
    destination_digest = models.CharField(max_length=128, null=True)

    class Meta:
        db_table = "password_reset_tokens"
        constraints = [
            models.UniqueConstraint(fields=["user", "purpose"], condition=Q(used_at=None, revoked_at=None),
                                    name="one_live_account_token"),
            models.CheckConstraint(condition=Q(purpose__in=["activate", "reset"]), name="token_known_purpose"),
        ]
