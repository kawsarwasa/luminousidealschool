from django.db import models
from django.db.models import F, Q
from django.utils import timezone

from academics.models import OPTIONAL, Scoped, label, ref, tenant_key
from core.models import SchoolScopedModel


class Session(Scoped):
    academic_year = ref("schools.AcademicYear", "শিক্ষাবর্ষ")
    title = label("ভর্তি সেশনের নাম", 160)
    start_date = models.DateField("শুরু")
    end_date = models.DateField("শেষ")
    status = models.CharField(max_length=20, default="draft")
    revision = models.PositiveBigIntegerField(default=1)
    closed_at = models.DateTimeField(**OPTIONAL)
    finalized_at = models.DateTimeField(**OPTIONAL)

    class Meta:
        db_table = "admission_sessions"
        constraints = [tenant_key("admission_sessions"),
            models.CheckConstraint(condition=Q(end_date__gte=F("start_date")), name="session_dates")]

    def __str__(self):
        return f"{self.title} · {self.academic_year}"


class Quota(Scoped):
    session = ref(Session, "সেশন", related_name="quotas")
    class_section = ref("academics.ClassSection", "শ্রেণি ও শাখা")
    seat_limit = models.PositiveIntegerField("সেশনের কোটা")

    class Meta:
        db_table = "admission_class_capacity"
        constraints = [models.UniqueConstraint(fields=["session","class_section"], name="session_target_quota")]


class Sequence(SchoolScopedModel):
    last_allocated = models.DecimalField(max_digits=36, decimal_places=0, default=0)

    class Meta:
        db_table = "admission_code_sequences"
        constraints = [models.UniqueConstraint(fields=["school"], name="application_sequence_school")]


class Application(Scoped):
    application_no = models.CharField(max_length=40)
    session = ref(Session, "সেশন")
    source = models.CharField(max_length=12)
    applied_class = ref("academics.SchoolClass", "শ্রেণি")
    medium = ref("schools.Medium", "মাধ্যম", **OPTIONAL)
    shift = ref("academics.Shift", "শিফট", **OPTIONAL)
    preferred_section = ref("academics.Section", "শাখা", **OPTIONAL)
    preferred_group = ref("academics.AcademicGroup", "বিভাগ", **OPTIONAL)
    preferred_optional_subject = ref("academics.Subject", "বিষয়", **OPTIONAL)
    status = models.CharField(max_length=30, default="draft")
    submitted_at = models.DateTimeField(**OPTIONAL)
    admission_date = models.DateField(**OPTIONAL)
    existing_student = ref("students.Student", "শিক্ষার্থী", **OPTIONAL)
    declaration_accepted = models.BooleanField(default=False)
    revision = models.PositiveBigIntegerField(default=1)

    class Meta:
        db_table = "admission_applications"
        constraints = [tenant_key("admission_applications"),
            models.UniqueConstraint(fields=["school","application_no"], name="one_application_no")]


class Profile(Scoped):
    application = models.OneToOneField(Application, on_delete=models.PROTECT, related_name="profile")
    name_bn = label("বাংলা নাম", 200)
    name_en = label("ইংরেজি নাম", 200)
    dob = models.DateField()
    birth_registration_no = models.CharField(max_length=32, **OPTIONAL)
    gender = models.CharField(max_length=20)
    blood_group = models.CharField(max_length=8, **OPTIONAL)
    religion = models.CharField(max_length=60, **OPTIONAL)
    present_address = models.TextField()
    permanent_address = models.TextField(**OPTIONAL)
    previous_school = models.CharField(max_length=200, **OPTIONAL)

    class Meta:
        db_table = "admission_application_profiles"


class Contact(Scoped):
    application = ref(Application, "আবেদন", related_name="contacts")
    name = label("অভিভাবক", 200)
    relationship = models.CharField(max_length=30)
    phone = models.CharField(max_length=32, **OPTIONAL)
    occupation = models.CharField(max_length=120, **OPTIONAL)
    is_primary = models.BooleanField(default=True)
    is_emergency_contact = models.BooleanField(default=False)
    emergency_phone = models.CharField(max_length=32, **OPTIONAL)

    class Meta:
        db_table = "admission_application_guardians"
        constraints = [models.UniqueConstraint(fields=["application"], condition=Q(is_primary=True),
                                               name="primary_admission_contact")]


class Plan(Scoped):
    application = ref(Application, "আবেদন", related_name="plans")
    reviewed_revision = models.PositiveBigIntegerField()
    class_section = ref("academics.ClassSection", "শাখা")
    optional_class_subject = ref("academics.ClassSubject", "বিষয়", **OPTIONAL)
    roll_mode = models.CharField(max_length=12)
    proposed_roll = models.PositiveIntegerField(**OPTIONAL)
    effective_from = models.DateField()
    admission_date = models.DateField()
    fingerprint = models.CharField(max_length=128)
    reviewed_by = ref("accounts.User", "প্রস্তুতকারী")
    reviewed_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = "admission_placement_plans"
        constraints = [tenant_key("admission_plans"),
            models.UniqueConstraint(fields=["application","reviewed_revision"], name="one_placement_revision")]


class AdmissionReview(Scoped):
    application = ref(Application, "আবেদন", related_name="reviews")
    review_type = models.CharField(max_length=30)
    decision = models.CharField(max_length=30)
    reviewed_revision = models.PositiveBigIntegerField()
    input_fingerprint = models.CharField(max_length=128)
    reason = models.CharField(max_length=1000)
    reviewed_by = ref("accounts.User", "যাচাইকারী")
    reviewed_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = "admission_reviews"


class Decision(Scoped):
    application = ref(Application, "আবেদন", related_name="decisions")
    decision = models.CharField(max_length=30)
    decided_by = ref("accounts.User", "সিদ্ধান্তদাতা")
    decided_at = models.DateTimeField(default=timezone.now)
    remarks = models.TextField(**OPTIONAL)
    reviewed_revision = models.PositiveBigIntegerField()
    operation_reference = models.UUIDField()
    prior_decision = ref("self", "আগের সিদ্ধান্ত", related_name="+", **OPTIONAL)
    reason_code = models.CharField(max_length=40, **OPTIONAL)

    class Meta:
        db_table = "admission_decisions"
        constraints = [tenant_key("admission_decisions"),
            models.UniqueConstraint(fields=["school","operation_reference"], name="one_admission_decision")]


class Hold(Scoped):
    application = ref(Application, "আবেদন")
    session = ref(Session, "সেশন")
    class_section = ref("academics.ClassSection", "শাখা")
    placement_plan = ref(Plan, "বিন্যাস")
    reviewed_revision = models.PositiveBigIntegerField()
    status = models.CharField(max_length=20, default="held")
    expires_at = models.DateTimeField()
    consumed_at = models.DateTimeField(**OPTIONAL)
    released_at = models.DateTimeField(**OPTIONAL)

    class Meta:
        db_table = "admission_seat_reservations"
        constraints = [models.UniqueConstraint(fields=["application"], condition=Q(status="held"),
                                               name="one_held_seat")]


class Confirmation(Scoped):
    application = models.OneToOneField(Application, on_delete=models.PROTECT, related_name="confirmation")
    student = ref("students.Student", "শিক্ষার্থী")
    enrollment = ref("students.Enrollment", "ভর্তি")
    confirmed_at = models.DateTimeField(default=timezone.now)
    reviewed_revision = models.PositiveBigIntegerField()
    placement_plan = ref(Plan, "বিন্যাস")
    request_fingerprint = models.CharField(max_length=128)
    reversed_at = models.DateTimeField(**OPTIONAL)
    reversal_reference = models.UUIDField(**OPTIONAL)
    confirmation_snapshot = models.JSONField()

    class Meta:
        db_table = "admission_enrollments"
        constraints = [models.UniqueConstraint(fields=["enrollment"], name="one_conversion_per_enrollment")]


class SubmissionEvidence(SchoolScopedModel):
    application = ref(Application, "আবেদন", related_name="declarations")
    application_revision = models.PositiveBigIntegerField()
    declaration_version_ref = models.CharField(max_length=80)
    accepted_at = models.DateTimeField(default=timezone.now)
    request_fingerprint = models.CharField(max_length=128)
    operation_reference = models.UUIDField()

    class Meta:
        db_table = "admission_public_submission_evidence"
        constraints = [
            models.UniqueConstraint(fields=["school","operation_reference"], name="unique_public_submission"),
            models.UniqueConstraint(fields=["application","application_revision"], name="one_revision_declaration")]


class TrackingToken(SchoolScopedModel):
    application = ref(Application,"আবেদন",related_name="tracking_tokens")
    token_hash = models.CharField(max_length=128, unique=True)
    expires_at = models.DateTimeField()
    revoked_at = models.DateTimeField(**OPTIONAL)

    class Meta:
        db_table = "admission_tracking_tokens"
        constraints = [models.UniqueConstraint(fields=["application"], condition=Q(revoked_at=None),
                                               name="one_current_tracking_key")]


class PublicRate(SchoolScopedModel):
    context_digest = models.CharField(max_length=64)
    minute = models.PositiveBigIntegerField()
    attempted = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "admission_public_request_counts"
        constraints = [models.UniqueConstraint(fields=["school","context_digest","minute"], name="public_window_count")]
