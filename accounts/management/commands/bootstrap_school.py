"""Initial deployment only. Both the review and the exact provisioning plan must be pinned."""
import hashlib
import json
from pathlib import Path
from uuid import UUID

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured, ValidationError
from django.core.management.base import BaseCommand, CommandError
from django.core.validators import validate_email
from django.db import IntegrityError, transaction
from django.utils import timezone

from accounts.delivery import deliver, verify_channel
from accounts.mfa import _keyring
from accounts.models import (CriticalEvent, Permission, Role, RolePermission, SchoolSecurityPolicy,
                             User, UserRole)
from accounts.recovery import send_private_token
from accounts.review import load_decisions
from schools.forms import SchoolIdentityForm
from schools.models import School
from schools.workflow import profile_options


class Command(BaseCommand):
    help = "Validate a private initial operator plan. Use --apply only for the reviewed initial deployment."

    def add_arguments(self, parser):
        parser.add_argument("plan", type=Path)
        parser.add_argument("--apply", action="store_true")

    def handle(self, plan, apply=False, **options):
        try:
            raw = plan.read_bytes()
            if hashlib.sha256(raw).hexdigest() != settings.BOOTSTRAP_SHA256:
                raise CommandError("Provisioning plan fingerprint mismatch.")
            data = json.loads(raw)
            school_id = UUID(settings.LUMINOUS_SCHOOL_ID)
            approved = load_decisions(settings.PERMISSION_REVIEW_FILE, settings.PERMISSION_REVIEW_SHA256, school_id)
            if (data["school_id"] != str(school_id) or data["review_sha256"] != settings.PERMISSION_REVIEW_SHA256
                    or not data["operators"] or not data["approval_reference"].strip()):
                raise CommandError("The approved plan must match this deployment and review.")
            _keyring()
            verify_channel()
            with transaction.atomic():
                self.provision(school_id, data, approved)
                if not apply:
                    transaction.set_rollback(True)
        except (OSError, ValueError, TypeError, AttributeError, KeyError, ValidationError, ImproperlyConfigured,
                IntegrityError):
            raise CommandError("Cannot provision. Check the pinned inputs, channel and existing records.") from None
        self.stdout.write("School and invitations committed." if apply else "Preflight passed. No changes retained.")

    def provision(self, school_id, data, approved):
        identity = data["identity"]
        if (set(identity) - set(SchoolIdentityForm.Meta.fields)
                or (identity.get("eiin") is not None and not isinstance(identity["eiin"], str))):
            raise CommandError("Invalid school identity input.")
        form = SchoolIdentityForm(identity, instance=School(pk=school_id), **profile_options())
        if not form.is_valid():
            raise CommandError("Invalid identity fields. Check the school identity preflight.")
        # Insert only, even if an existing row has this exact deployment UUID.
        school = form.instance
        school.save(force_insert=True)
        SchoolSecurityPolicy.objects.create(school=school, mfa_policy={"review_sha256": settings.PERMISSION_REVIEW_SHA256})
        recipients = set()
        for item in data["operators"]:
            if set(item) != {"username", "role", "actions", "email", "verification_reference"}:
                raise CommandError("Use only the operator fields in the deployment guide.")
            email = item["email"].strip()
            validate_email(email)
            if not item["verification_reference"].strip() or email.casefold() in recipients:
                raise CommandError("Distinct verified destinations required.")
            recipients.add(email.casefold())
            role = Role(school=school, name=item["role"].strip())
            role.full_clean()
            role.save()
            user = User.objects.create_user(item["username"], school, User.Identity.UNLINKED_ADMIN,
                                            email=email, email_verified_at=timezone.now(), mfa_required=True)
            if not item["actions"]:
                raise CommandError("An operator needs explicit reviewed school actions.")
            for key in item["actions"]:
                scope, mfa = approved[key]
                module, action = key.split(":")
                if scope != "school" or module not in {"M02", "M03", "M04", "M05", "M06", "M07", "M08", "M09", "M10", "M11", "M12", "M13"}:
                    raise CommandError("Unsupported module or scope for initial school provisioning.")
                permission, _ = Permission.objects.get_or_create(module_code=module, action_code=action,
                    defaults={"scope_kind": scope, "requires_privileged_mfa": mfa})
                if not permission.is_enabled or (permission.scope_kind, permission.requires_privileged_mfa) != (scope, mfa):
                    raise CommandError("Review conflicts with an existing registry entry.")
                RolePermission.objects.create(school=school, role=role, permission=permission)
            UserRole.objects.create(school=school, role=role, user=user)
            CriticalEvent.objects.create(school=school, module_code="M05", action="bootstrap_operator",
                object_type="users", object_id=user.pk, change_summary={"role": str(role.pk),
                "plan_digest": settings.BOOTSTRAP_SHA256, "grants": sorted(item["actions"])})
            send_private_token(user_id=user.pk, purpose="activate", deliver=deliver)
