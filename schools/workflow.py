"""Called within the operator transaction after acquiring the school's policy lock."""
import hashlib
import json

from django.conf import settings
from django.core.exceptions import PermissionDenied, ValidationError
from django.core.serializers.json import DjangoJSONEncoder
from django.utils import timezone

from accounts.access import lock_policy, require, school_grants
from accounts.models import CriticalEvent
from .config_forms import MediumForm, ProfileForm
from .config_models import MEDIUMS
from .models import (AcademicYear, ChangeAction, ChangeRequest, ConfigurationVersion,
                     Medium, OutboxEvent, School, SchoolSettings)

CHANGES = {
    "profile": ("school", "edit_school_information", "InstitutionIdentityChanged"),
    "year": ("academic_year", "activate_academic_year", "AcademicYearLifecycleChanged"),
    "medium": ("school_mediums", "manage_academic_mediums", "AcademicMediumAvailabilityChanged"),
}
STEPS = {
    "submit": ("draft", "pending_review", "submit_configuration"),
    "return": ("pending_review", "returned", "review_configuration"),
    "approve": ("pending_review", "approved", "approve_configuration"),
    "apply": ("approved", "applied", "apply_configuration"),
}


def canonical(data):
    return json.dumps(data, cls=DjangoJSONEncoder, sort_keys=True, separators=(",", ":"))


def latest(school):
    return ConfigurationVersion.objects.filter(school=school).order_by("-version").first()


def version_number(school):
    current = latest(school)
    return current.version if current else 0


def check_base(request):
    current = latest(request.school)
    if request.POST.get("base") != str(current.version if current else 0):
        raise ValidationError("সেটিংস বদলেছে। পেজটি আবার খুলুন।")
    return current


def audit(request, action, obj, **summary):
    CriticalEvent.objects.create(school=request.school, actor=request.user, module_code="M04",
        action=action, object_type=obj._meta.db_table, object_id=obj.pk, change_summary=summary)


def event(request, name, obj, fields, version=None, ref=None):
    OutboxEvent.objects.create(school=request.school, source_module="M04", actor=request.user, event_type=name,
        entity_id=obj.pk, entity_type=obj._meta.db_table, changed_fields=sorted(fields),
        configuration_version=version, change_reference=ref)


def record(request, obj, changes, name, change=None):
    current = latest(request.school)
    snapshot = dict(current.settings_snapshot) if current else {}
    if name == "AcademicYearLifecycleChanged":
        for key, value in snapshot.items():
            if key.startswith("AcademicYearLifecycleChanged:") and value.get("status") == "active":
                value["status"] = "inactive"
    snapshot[f"{name}:{obj.pk}"] = changes
    version = ConfigurationVersion.objects.create(
        school=request.school, version=current.version + 1 if current else 1,
        settings_snapshot=json.loads(canonical(snapshot)), change_request=change,
        approved_by=change.approved_by if change else request.user,
    )
    audit(request, name, obj, fields=sorted(changes), version=version.version)
    event(request, name, obj, changes, version.version, change.pk if change else None)
    return version


def fingerprint(change):
    bound = [change.school_id, change.category, change.target_entity_type, change.target_entity_id,
             change.base_version_id, change.revision_number, change.proposed_changes]
    return hashlib.sha256(canonical(bound).encode()).hexdigest()


def log_step(request, change, action, previous, remarks=""):
    ChangeAction.objects.create(school=request.school, change_request=change, actor=request.user,
        revision_number=change.revision_number, action=action, from_status=previous, to_status=change.status,
        remarks=remarks, payload_hash=change.payload_hash, revision_snapshot=change.proposed_changes, outcome="success")
    audit(request, action, change, previous=previous, status=change.status, revision=change.revision_number)
    event(request, "ConfigurationWorkflowChanged", change, ["status"], ref=change.pk)


def profile_data(obj):
    return {name: getattr(obj, "board_id" if name == "board" else name) for name in ProfileForm.Meta.fields}


def profile_options():
    return getattr(settings, "SCHOOL_IDENTITY_REQUIREMENTS", {})


def validate_target(request, kind, target, data, applying=False):
    school = School.objects.select_for_update().get(pk=request.school.pk)
    if kind == "year":
        year = AcademicYear.objects.select_for_update().filter(school=school, pk=target, status="draft").first()
        if not year or data != {"status": "active", "name": year.name, "start": year.start_date.isoformat(),
                                 "end": year.end_date.isoformat()}:
            raise ValidationError("শিক্ষাবর্ষের তথ্য পরিবর্তিত হয়েছে।")
        if applying:
            if AcademicYear.objects.filter(school=school, status__in=["active", "inactive"],
                    start_date__lte=year.end_date, end_date__gte=year.start_date).exists():
                raise ValidationError("অন্য শিক্ষাবর্ষের সঙ্গে তারিখ মিলেছে। নির্ভরতা পর্যালোচনা প্রয়োজন।")
            AcademicYear.objects.filter(school=school, status="active").update(status="inactive", updated_at=timezone.now())
            year.status = "active"
            year.save()
        return year
    if target != school.pk:
        raise PermissionDenied
    if kind == "profile":
        form = ProfileForm(data, instance=school, **profile_options())
        if not form.is_valid() or json.loads(canonical(profile_data(form.instance))) != data:
            raise ValidationError("বিদ্যালয়ের তথ্য পুনরায় যাচাই করুন।")
        if applying:
            form.save()
    elif kind == "medium":
        form = MediumForm(data)
        if not form.is_valid() or form.cleaned_data != data:
            raise ValidationError("অনুমোদিত মাধ্যম নির্বাচন করুন।")
        enabled = set(Medium.objects.filter(school=school, is_enabled=True).values_list("code", flat=True))
        if enabled - set(data["enabled"]):
            raise ValidationError("মাধ্যম বন্ধ করতে ভর্তি ও শ্রেণির নির্ভরতা যাচাই প্রয়োজন।")
        if applying:
            for code in data["enabled"]:
                Medium.objects.update_or_create(school=school, code=code, defaults={"name": MEDIUMS[code], "is_enabled": True})
            school_settings, _ = SchoolSettings.objects.get_or_create(school=school)
            school_settings.default_medium = Medium.objects.get(school=school, code=data["default"], is_enabled=True)
            school_settings.save()
    else:
        raise PermissionDenied
    return school


def draft(request, kind, target, payload):
    entity, permission, _ = CHANGES[kind]
    require(request, "M04:save_configuration_draft", "M04:" + permission)
    if kind == "medium":
        require(request, "M04:set_default_medium")
    base = check_base(request)
    data = json.loads(canonical(payload))
    validate_target(request, kind, target, data)
    previous = None
    if request.POST.get("revise"):
        change = ChangeRequest.objects.select_for_update().filter(
            school=request.school, category=kind, target_entity_id=target, status="returned",
            pk=request.POST["revise"], submitted_by=request.user, payload_hash=request.POST.get("old_hash")).first()
        if not change or change.payload_hash != fingerprint(change):
            raise ValidationError("সংশোধনের প্রস্তাব আর কার্যকর নেই।")
        previous = change.status
        change.revision_number += 1
        change.proposed_changes, change.base_version = data, base
        change.status, change.submitted_by, change.submitted_at = "draft", None, None
    else:
        change = ChangeRequest(school=request.school, category=kind, target_entity_type=entity, target_entity_id=target,
                               proposed_changes=data, base_version=base)
    change.payload_hash = fingerprint(change)
    change.save()
    log_step(request, change, "draft", previous)
    return change


def transition(request, change, action):
    if action not in STEPS or change.category not in CHANGES:
        raise PermissionDenied
    before, after, grant = STEPS[action]
    require(request, "M04:" + grant, critical=action in ("approve", "apply"))
    if (request.POST.get("fingerprint") != change.payload_hash or change.payload_hash != fingerprint(change)
            or not change.actions.filter(action="draft", payload_hash=change.payload_hash).exists()):
        raise ValidationError("প্রস্তাব পরিবর্তিত হয়েছে। আবার যাচাই করুন।")
    if action == "apply" and change.status == "applied":
        return
    if change.status != before or change.base_version != latest(request.school):
        raise ValidationError("এই প্রস্তাবের অবস্থা অথবা কার্যকর সংস্করণ বদলে গেছে।")
    author = change.actions.get(action="draft", revision_number=change.revision_number).actor_id
    if action == "submit" and request.user.pk != author:
        raise PermissionDenied
    remarks = request.POST.get("remarks", "").strip()
    if len(remarks) > 1000 or (action == "return" and not remarks):
        raise ValidationError("ফেরত দেওয়ার কারণ লিখুন। সর্বোচ্চ ১০০০ অক্ষর।")
    if action in ("approve", "apply"):
        if request.POST.get("confirm") != "yes":
            raise ValidationError("সিদ্ধান্ত নিশ্চিত করুন।")
        if action == "approve":
            require(request, "M04:review_configuration")
            if request.user.pk in (author, change.submitted_by_id):
                raise PermissionDenied
        else:
            if not change.actions.filter(action="approve", actor=change.approved_by, payload_hash=change.payload_hash).exists():
                raise PermissionDenied
            current_grants = school_grants(change.approved_by, lock_policy())
            if not {"M04:approve_configuration", "M04:review_configuration"} <= current_grants:
                raise PermissionDenied
    if action != "return":
        obj = validate_target(request, change.category, change.target_entity_id,
                              change.proposed_changes, applying=action == "apply")
    now = timezone.now()
    if action == "submit":
        change.submitted_by, change.submitted_at = request.user, now
    elif action == "approve":
        change.approved_by, change.approved_at = request.user, now
    elif action == "apply":
        change.applied_at = now
        version = record(request, obj, change.proposed_changes, CHANGES[change.category][2], change)
        if change.category == "medium":
            event(request, "DefaultMediumChanged", obj, ["default_medium"], version.version, change.pk)
    change.status = after
    change.save()
    log_step(request, change, action, before, remarks)
