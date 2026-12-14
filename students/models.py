from django.db import models
from django.db.models import F, Q
from django.utils import timezone

from academics.models import Scoped, OPTIONAL, label, ref, tenant_key
from core.identity import phone
from core.models import SchoolScopedModel


class StudentSequence(SchoolScopedModel):
    last_allocated = models.DecimalField(max_digits=37, decimal_places=0, default=0)

    class Meta:
        db_table = "student_code_sequences"
        constraints = [models.UniqueConstraint(fields=["school"], name="student_sequence_school")]


class Student(Scoped):
    student_code = models.CharField(max_length=40, editable=False)
    name_bn = label("বাংলা নাম", 200)
    name_en = label("ইংরেজি নাম", 200)
    date_of_birth = models.DateField("জন্মতারিখ")
    birth_registration_no = models.CharField("জন্মনিবন্ধন নম্বর", max_length=32, **OPTIONAL)
    gender = label("লিঙ্গ", 20)
    blood_group = models.CharField("রক্তের গ্রুপ", max_length=8, choices=[
        (g+s, g+s) for g in ("A","B","O","AB") for s in ("+", "-")], **OPTIONAL)
    religion = models.CharField("ধর্ম", max_length=60, **OPTIONAL)
    present_address = models.TextField("বর্তমান ঠিকানা", max_length=2000)
    permanent_address = models.TextField("স্থায়ী ঠিকানা", max_length=2000, **OPTIONAL)
    admission_date = models.DateField("ভর্তির তারিখ", default=timezone.localdate)
    previous_school = models.CharField("আগের বিদ্যালয়", max_length=200, **OPTIONAL)
    status = models.CharField(max_length=20, default="active")
    revision = models.PositiveBigIntegerField(default=1)

    class Meta:
        db_table = "students"
        constraints = [tenant_key("students"),
            models.UniqueConstraint(fields=["school", "student_code"], name="student_permanent_code"),
            models.UniqueConstraint(fields=["school", "birth_registration_no"], name="student_birth_unique"),
            models.CheckConstraint(condition=Q(admission_date__gte=F("date_of_birth")), name="student_dates")]

    def __str__(self):
        return f"{self.student_code} · {self.name_bn}"


class Guardian(Scoped):
    name = label("অভিভাবকের নাম", 200)
    occupation = models.CharField("পেশা", max_length=120, **OPTIONAL)
    phone = models.CharField("ফোন", max_length=32, validators=[phone], **OPTIONAL)
    address = models.TextField("ঠিকানা", max_length=2000, **OPTIONAL)
    revision = models.PositiveBigIntegerField(default=1)

    class Meta:
        db_table = "guardians"
        constraints = [tenant_key("guardians")]

    def __str__(self):
        return f"{self.name} · {str(self.pk)[:8]}"


class GuardianLink(Scoped):
    student = ref(Student, "শিক্ষার্থী", related_name="contacts")
    guardian = ref(Guardian, "অভিভাবক")
    relationship = label("সম্পর্ক", 30)
    is_primary = models.BooleanField(default=True)
    is_emergency_contact = models.BooleanField(default=False)
    emergency_phone = models.CharField("জরুরি ফোন", max_length=32, validators=[phone], **OPTIONAL)
    linked_at = models.DateTimeField(default=timezone.now)
    unlinked_at = models.DateTimeField(**OPTIONAL)

    class Meta:
        db_table = "student_guardians"
        constraints = [models.UniqueConstraint(fields=["student"], condition=Q(is_primary=True, unlinked_at=None),
                                               name="one_effective_primary_guardian")]


class Enrollment(Scoped):
    student = ref(Student, "শিক্ষার্থী", related_name="enrollments")
    class_section = ref("academics.ClassSection", "শাখা")
    academic_year = ref("schools.AcademicYear", "শিক্ষাবর্ষ")
    roll_no = models.PositiveIntegerField()
    status = models.CharField(max_length=20, default="active")
    effective_from = models.DateField()
    effective_to = models.DateField(**OPTIONAL)
    previous_enrollment = ref("self", "পুরনো ভর্তি", **OPTIONAL)

    class Meta:
        db_table = "student_enrollments"
        constraints = [tenant_key("enrollments"),
            models.CheckConstraint(condition=Q(roll_no__gt=0, effective_to__gt=F("effective_from")), name="roll_interval"),
            models.UniqueConstraint(fields=["student","academic_year"], condition=Q(effective_to=None, status="active"),
                                    name="one_open_placement"),
            models.UniqueConstraint(fields=["class_section","roll_no"], condition=Q(effective_to=None, status="active"),
                                    name="one_active_roll")]


class Roll(Scoped):
    class_section = ref("academics.ClassSection", "শাখা")
    student = ref(Student, "শিক্ষার্থী")
    roll_no = models.PositiveIntegerField()
    reserved_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = "student_roll_reservations"
        constraints = [models.UniqueConstraint(fields=["class_section", "roll_no"], name="roll_permanent_owner"),
                       models.CheckConstraint(condition=Q(roll_no__gt=0), name="positive_reserved_roll")]


class StudentSubject(Scoped):
    enrollment = ref(Enrollment, "ভর্তি", related_name="subjects")
    class_subject = ref("academics.ClassSubject", "বিষয়")
    subject_type = models.CharField(max_length=20)
    effective_from = models.DateField()
    effective_to = models.DateField(**OPTIONAL)
    voided_at = models.DateTimeField(**OPTIONAL)

    class Meta:
        db_table = "student_subjects"
        constraints = [models.UniqueConstraint(fields=["enrollment","class_subject"], condition=Q(voided_at=None),
                                               name="subject_per_enrollment")]


class Receipt(SchoolScopedModel):
    source_module = models.CharField(max_length=12)
    operation_type = models.CharField(max_length=40)
    operation_reference = models.UUIDField()
    request_fingerprint = models.CharField(max_length=128)
    student = ref(Student, "শিক্ষার্থী", **OPTIONAL)
    enrollment = ref(Enrollment, "ভর্তি", **OPTIONAL)
    committed_at = models.DateTimeField(default=timezone.now)
    safe_result_summary = models.JSONField()

    class Meta:
        db_table = "student_operation_receipts"
        constraints = [models.UniqueConstraint(fields=["school", "source_module", "operation_type", "operation_reference"],
                                                name="student_operation_once")]
