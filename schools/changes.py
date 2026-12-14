"""Approval, immutable history and transactional delivery records for M04."""
import uuid

from django.conf import settings
from django.db import models
from django.db.models import Q
from django.utils import timezone

from core.models import SchoolScopedModel


class ChangeRequest(SchoolScopedModel):
    category = models.CharField(max_length=40)
    target_entity_type = models.CharField(max_length=80)
    target_entity_id = models.UUIDField(null=True)
    base_version = models.ForeignKey("ConfigurationVersion", null=True, on_delete=models.PROTECT)
    proposed_changes = models.JSONField()
    payload_hash = models.CharField(max_length=64)
    revision_number = models.PositiveIntegerField(default=1)
    status = models.CharField(max_length=20, default="draft")
    submitted_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.PROTECT,
                                     db_column="submitted_by", related_name="+")
    submitted_at = models.DateTimeField(null=True)
    approved_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.PROTECT,
                                    db_column="approved_by", related_name="+")
    approved_at = models.DateTimeField(null=True)
    applied_at = models.DateTimeField(null=True)

    class Meta:
        db_table = "configuration_change_requests"
        constraints = [
            models.UniqueConstraint(fields=["school", "id"], name="change_school_target"),
            models.CheckConstraint(condition=Q(revision_number__gte=1), name="change_revision_valid"),
            models.CheckConstraint(condition=Q(status__in=["draft", "pending_review", "returned", "approved", "applied"]),
                                   name="change_status_valid"),
            models.CheckConstraint(condition=(~Q(status__in=["approved", "applied"]) |
                Q(approved_by__isnull=False, approved_at__isnull=False, submitted_by__isnull=False)),
                name="change_approval_evidence"),
            models.CheckConstraint(condition=Q(status="applied", applied_at__isnull=False) |
                                   (~Q(status="applied") & Q(applied_at__isnull=True)), name="change_apply_time"),
        ]


class ChangeAction(SchoolScopedModel):
    change_request = models.ForeignKey(ChangeRequest, on_delete=models.PROTECT, related_name="actions")
    revision_number = models.PositiveIntegerField()
    action = models.CharField(max_length=30)
    from_status = models.CharField(max_length=20, null=True)
    to_status = models.CharField(max_length=20)
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    remarks = models.TextField(blank=True)
    action_at = models.DateTimeField(default=timezone.now)
    payload_hash = models.CharField(max_length=64)
    revision_snapshot = models.JSONField()
    outcome = models.CharField(max_length=20)

    class Meta:
        db_table = "configuration_change_actions"
        constraints = [models.UniqueConstraint(fields=["change_request", "revision_number", "action"],
                                               name="unique_change_transition")]


class ConfigurationVersion(SchoolScopedModel):
    version = models.PositiveIntegerField()
    settings_snapshot = models.JSONField()
    approved_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT,
                                    db_column="approved_by", related_name="+")
    effective_at = models.DateTimeField(default=timezone.now)
    change_request = models.OneToOneField(ChangeRequest, null=True, on_delete=models.PROTECT)

    class Meta:
        db_table = "configuration_versions"
        constraints = [
            models.UniqueConstraint(fields=["school", "version"], name="config_version_unique"),
            models.UniqueConstraint(fields=["school", "id"], name="version_school_target"),
            models.CheckConstraint(condition=Q(version__gt=0), name="config_positive"),
        ]


class OutboxEvent(SchoolScopedModel):
    event_type = models.CharField(max_length=100)
    schema_version = models.PositiveIntegerField(default=1)
    source_module = models.CharField(max_length=12)
    entity_type = models.CharField(max_length=80)
    entity_id = models.UUIDField()
    configuration_version = models.PositiveIntegerField(null=True)
    academic_scope = models.JSONField(null=True)
    changed_fields = models.JSONField()
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.PROTECT)
    occurred_at = models.DateTimeField(default=timezone.now)
    correlation_id = models.UUIDField(default=uuid.uuid4)
    change_reference = models.UUIDField(null=True)

    class Meta:
        db_table = "event_outbox"
        constraints = [models.UniqueConstraint(fields=["school", "id"], name="event_tenant_id")]


class EventDelivery(SchoolScopedModel):
    event = models.ForeignKey(OutboxEvent, on_delete=models.PROTECT)
    consumer_code = models.CharField(max_length=100)
    status = models.CharField(max_length=20, default="pending")
    attempt_count = models.PositiveIntegerField(default=0)
    next_retry_at = models.DateTimeField(null=True)
    lease_token = models.UUIDField(null=True)
    lease_until = models.DateTimeField(null=True)
    processed_at = models.DateTimeField(null=True)
    last_error_code = models.CharField(max_length=100, null=True)

    class Meta:
        db_table = "event_deliveries"
        constraints = [
            models.UniqueConstraint(fields=["event", "consumer_code"], name="one_event_delivery"),
            models.CheckConstraint(condition=Q(status__in=["pending", "processing", "retry", "processed", "failed"]),
                                   name="delivery_state"),
            models.CheckConstraint(condition=Q(status="processing", lease_token__isnull=False, lease_until__isnull=False)
                | (~Q(status="processing") & Q(lease_token=None, lease_until=None)), name="delivery_has_lease"),
        ]
        indexes = [models.Index(fields=["school", "consumer_code", "status", "next_retry_at"], name="outbox_ready")]
