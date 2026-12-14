from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import F, Q
from django.db.models.functions import Lower

from academics.models import Master, Scoped, OPTIONAL, label, ref, tenant_key, unique_ci


TYPES = [("teacher", "শিক্ষক"), ("employee", "কর্মচারী")]


class Department(Master):
    name = label("দপ্তর বা বিভাগ", 100)
    description = models.TextField("বিবরণ", **OPTIONAL)

    class Meta:
        db_table = "departments"
        constraints = [tenant_key("departments"), unique_ci("department_name", "name")]


class EmploymentType(Master):
    name = label("নিয়োগের ধরন", 80)
    description = models.TextField("বিবরণ", **OPTIONAL)

    class Meta:
        db_table = "employment_types"
        constraints = [tenant_key("employment_types"), unique_ci("employment_name", "name")]


class Designation(Master):
    name = label("পদবি", 100)
    staff_type = models.CharField("কর্মীর ধরন", choices=TYPES, max_length=20)
    department = ref(Department, "বিভাগ", **OPTIONAL)
    rank = models.PositiveSmallIntegerField("ক্রম", **OPTIONAL)

    class Meta:
        db_table = "designations"
        constraints = [tenant_key("designations"),
            models.UniqueConstraint("school", "staff_type", Lower("name"), name="designation_per_type")]


class Appointment(Scoped):
    staff = ref("staff.Staff", "কর্মী", related_name="appointments")
    designation = ref(Designation, "পদবি")
    employment_type = ref(EmploymentType, "নিয়োগের ধরন")
    department = ref(Department, "বিভাগ", **OPTIONAL)
    effective_from = models.DateField()
    effective_to = models.DateField(**OPTIONAL)
    revision = models.PositiveBigIntegerField(default=1)

    class Meta:
        db_table = "staff_appointments"
        constraints = [tenant_key("appointments"),
            models.UniqueConstraint(fields=["staff"], condition=Q(effective_to=None), name="one_open_appointment"),
            models.CheckConstraint(condition=Q(effective_to__gt=F("effective_from")), name="appointment_interval")]


class LeaveType(Master):
    name = label("ছুটির নাম", 80)
    applicable_staff_type = models.CharField("প্রযোজ্য", choices=TYPES+[("all", "সকল কর্মী")], max_length=20)
    day_count_policy = models.CharField("গণনা", choices=[("calendar", "সব দিন"), ("working", "কর্মদিবস")], max_length=20)

    class Meta:
        db_table = "leave_types"
        constraints = [tenant_key("leave_types"), unique_ci("leave_type_name", "name")]


class Entitlement(Scoped):
    staff = ref("staff.Staff", "কর্মী")
    academic_year = ref("schools.AcademicYear", "শিক্ষাবর্ষ")
    leave_type = ref(LeaveType, "ছুটির ধরন")
    entitled_days = models.DecimalField("প্রাপ্য দিন", max_digits=7, decimal_places=2)

    class Meta:
        db_table = "leave_entitlements"
        constraints = [tenant_key("entitlements"),
            models.UniqueConstraint(fields=["staff", "academic_year", "leave_type"], name="unique_entitlement"),
            models.CheckConstraint(condition=Q(entitled_days__gte=0), name="nonnegative_allowance")]

    def __str__(self):
        return f"{self.staff} · {self.academic_year} · {self.leave_type}"

    def clean(self):
        super().clean()
        if self.staff_id and self.leave_type_id and self.leave_type.applicable_staff_type not in ("all", self.staff.staff_type):
            raise ValidationError("এই ছুটির ধরন নির্বাচিত কর্মীর জন্য প্রযোজ্য নয়।")


class Leave(Scoped):
    staff = ref("staff.Staff", "কর্মী")
    leave_type = ref(LeaveType, "ছুটির ধরন")
    entitlement = ref(Entitlement, "কর্মী, বর্ষ ও ছুটির ধরন")
    start_date = models.DateField("শুরু")
    end_date = models.DateField("শেষ")
    counted_days = models.DecimalField(max_digits=7, decimal_places=2, **OPTIONAL)
    reason = models.TextField("কারণ", max_length=1000, **OPTIONAL)
    status = models.CharField(max_length=20, default="pending")
    approved_by = ref("accounts.User", "অনুমোদনকারী", db_column="approved_by", **OPTIONAL)
    decided_at = models.DateTimeField(**OPTIONAL)
    decision_remarks = models.TextField(**OPTIONAL)
    revision = models.PositiveBigIntegerField(default=1)
    calendar_version_reference = ref("schools.ConfigurationVersion", "ক্যালেন্ডার", db_column="calendar_version_reference", **OPTIONAL)
    counted_dates = models.JSONField(**OPTIONAL)

    class Meta:
        db_table = "leave_applications"
        constraints = [tenant_key("leave_applications"),
            models.CheckConstraint(condition=Q(end_date__gte=F("start_date")), name="leave_date_range")]


class LeaveDecision(Scoped):
    application = ref(Leave, "আবেদন")
    operation_reference = models.UUIDField(unique=True)
    old_status = models.CharField(max_length=20)
    new_status = models.CharField(max_length=20)
    decided_by = ref("accounts.User", "সিদ্ধান্তদাতা", db_column="decided_by")
    decided_at = models.DateTimeField()
    reason = models.TextField(**OPTIONAL)
    counted_days = models.DecimalField(max_digits=7, decimal_places=2, **OPTIONAL)
    prior_decision = ref("self", "আগের সিদ্ধান্ত", **OPTIONAL)
    reviewed_revision = models.PositiveBigIntegerField()

    class Meta:
        db_table = "leave_decisions"
        constraints = [tenant_key("leave_decisions"), models.UniqueConstraint(
            fields=["application","reviewed_revision"], name="one_leave_decision_per_revision")]
