from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import F, Q
from django.utils import timezone

from academics.models import Scoped, OPTIONAL, label, ref, tenant_key
from core.identity import digits, phone
from core.models import SchoolScopedModel
from hr.models import TYPES


class StaffSequence(SchoolScopedModel):
    last_allocated = models.DecimalField(max_digits=36, decimal_places=0, default=0)

    class Meta:
        db_table = "staff_code_sequences"
        constraints = [models.UniqueConstraint(fields=["school"], name="staff_sequence_per_school")]


class Staff(Scoped):
    staff_code = models.CharField(max_length=40, editable=False)
    staff_type = models.CharField(max_length=20, choices=TYPES)
    name_bn = label("বাংলা নাম", 200)
    name_en = label("ইংরেজি নাম", 200)
    dob = models.DateField("জন্মতারিখ", **OPTIONAL)
    gender = models.CharField("লিঙ্গ", max_length=20, **OPTIONAL)
    phone = models.CharField("ফোন", max_length=32, validators=[phone])
    email = models.EmailField("ইমেইল", **OPTIONAL)
    address = models.TextField("ঠিকানা", max_length=2000, **OPTIONAL)
    nid = models.CharField("জাতীয় পরিচয়পত্র নম্বর", max_length=32, **OPTIONAL)
    designation = ref("hr.Designation", "পদবি")
    employment_type = ref("hr.EmploymentType", "নিয়োগের ধরন")
    joining_date = models.DateField("যোগদান")
    status = models.CharField(max_length=20, default="active")
    revision = models.PositiveBigIntegerField(default=1)

    class Meta:
        db_table = "staff"
        constraints = [tenant_key("staff"), models.UniqueConstraint(fields=["school", "staff_code"], name="staff_id_unique"),
            models.UniqueConstraint(fields=["school", "nid"], name="staff_nid_review")]

    def __str__(self):
        return f"{self.staff_code} · {self.name_bn}"

    def clean(self):
        super().clean()
        self.nid = digits(self.nid)
        if self.nid and not (self.nid.isascii() and self.nid.isdigit()):
            raise ValidationError("পরিচয়পত্রের নম্বরে শুধুমাত্র অঙ্ক ব্যবহার করুন।")
        if self.joining_date and (self.joining_date > timezone.localdate() or (self.dob and self.dob >= self.joining_date)):
            raise ValidationError("জন্ম ও যোগদানের তারিখ যাচাই করুন।")
        if self.designation_id and self.designation.staff_type != self.staff_type:
            raise ValidationError("পদবি ও কর্মীর ধরন মিলছে না।")


class Teacher(Scoped):
    staff = models.OneToOneField(Staff, on_delete=models.PROTECT)
    mpo_index = models.CharField(max_length=40, **OPTIONAL)
    ntrca_registration = models.CharField(max_length=40, **OPTIONAL)
    max_daily_periods = models.PositiveSmallIntegerField(**OPTIONAL)
    max_weekly_periods = models.PositiveSmallIntegerField(**OPTIONAL)

    class Meta:
        db_table = "teachers"
        constraints = [tenant_key("teachers")]

    def __str__(self):
        return str(self.staff)


class Employee(Scoped):
    staff = models.OneToOneField(Staff, on_delete=models.PROTECT)
    department = ref("hr.Department", "বিভাগ", **OPTIONAL)

    class Meta:
        db_table = "employees"
        constraints = [tenant_key("employees")]


class TeacherMedium(Scoped):
    teacher = ref(Teacher, "শিক্ষক")
    medium = ref("schools.Medium", "মাধ্যম")

    class Meta:
        db_table = "teacher_medium_eligibilities"
        constraints = [models.UniqueConstraint(fields=["teacher", "medium"], name="unique_teacher_medium")]


class Expertise(Scoped):
    teacher = ref(Teacher, "শিক্ষক")
    subject = ref("academics.Subject", "বিষয়")

    class Meta:
        db_table = "teacher_expertise"
        constraints = [models.UniqueConstraint(fields=["teacher", "subject"], name="teacher_subject_once")]


class Assignment(Scoped):
    teacher = ref(Teacher, "শিক্ষক")
    class_section = ref("academics.ClassSection", "শ্রেণি ও শাখা")
    class_subject = ref("academics.ClassSubject", "বিষয়")
    effective_from = models.DateField("দায়িত্ব শুরু")
    effective_to = models.DateField("দায়িত্ব শেষের পরের দিন", **OPTIONAL)

    class Meta:
        db_table = "teacher_assignments"
        constraints = [tenant_key("assignments"), models.CheckConstraint(
            condition=Q(effective_to__gt=F("effective_from")), name="assignment_dates")]

    def clean(self):
        super().clean()
        if not (self.teacher_id and self.class_section_id and self.class_subject_id and self.effective_from):
            return
        section, course = self.class_section, self.class_subject
        section.clean()
        course.clean()
        if not section.compatible(course) or section.status != "active" or course.status != "active":
            raise ValidationError("শ্রেণি, শিক্ষাবর্ষ, বিভাগ ও মাধ্যম মিলছে না।")
        year = section.academic_year
        if not year.start_date <= self.effective_from <= year.end_date:
            raise ValidationError("দায়িত্ব শুরুর দিন শিক্ষাবর্ষের মধ্যে হতে হবে।")
        if self.effective_to and self.effective_to.toordinal() > year.end_date.toordinal()+1:
            raise ValidationError("দায়িত্ব শিক্ষাবর্ষের সীমা ছাড়িয়েছে।")
        if not TeacherMedium.objects.filter(teacher=self.teacher, medium=section.medium, school_id=self.school_id).exists():
            raise ValidationError("এই মাধ্যমে শিক্ষকের যোগ্যতা যাচাই হয়নি।")
        if not Expertise.objects.filter(teacher=self.teacher, subject=course.subject, school_id=self.school_id).exists():
            raise ValidationError("শিক্ষকের বিষয় যাচাই প্রয়োজন।")
        person = self.teacher.staff
        if person.status != "active" or not person.appointments.filter(
                effective_from__lte=self.effective_from, effective_to=None).exists():
            raise ValidationError("এই তারিখে কার্যকর নিয়োগ প্রয়োজন।")
        conflicts = Assignment.objects.filter(teacher=self.teacher, class_section=section, class_subject=course).exclude(pk=self.pk)
        if self.effective_to:
            conflicts = conflicts.filter(effective_from__lt=self.effective_to)
        if conflicts.filter(Q(effective_to=None) | Q(effective_to__gt=self.effective_from)).exists():
            raise ValidationError("একই সময়ে এই দায়িত্ব ইতিমধ্যে বরাদ্দ আছে।")


class Qualification(Scoped):
    staff = ref(Staff, "কর্মী")
    degree = label("ডিগ্রি", 160)
    institution = label("প্রতিষ্ঠান", 200)
    subject = models.CharField("বিষয়", max_length=160, **OPTIONAL)
    passing_year = models.PositiveSmallIntegerField("পাসের বছর", **OPTIONAL)
    result = models.CharField("ফলাফল", max_length=80, **OPTIONAL)
    revision = models.PositiveBigIntegerField(default=1)
    archived_at = models.DateTimeField(**OPTIONAL)
    supersedes = ref("self", "আগের তথ্য", **OPTIONAL)

    class Meta:
        db_table = "staff_qualifications"
        constraints = [tenant_key("qualifications")]

    def clean(self):
        super().clean()
        if self.passing_year is not None and not 1 <= self.passing_year <= timezone.localdate().year:
            raise ValidationError("পাসের বছর যাচাই করুন।")


class TeachingPolicy(Scoped):
    teacher = ref(Teacher, "শিক্ষক")
    academic_year = ref("schools.AcademicYear", "শিক্ষাবর্ষ")
    effective_from = models.DateField("কার্যকর শুরুর দিন")
    effective_to = models.DateField("শেষের পরের দিন", **OPTIONAL)

    class Meta:
        abstract = True

    def conflicts(self):
        qs = type(self).objects.filter(teacher=self.teacher, academic_year=self.academic_year).exclude(pk=self.pk)
        if self.effective_to:
            qs = qs.filter(effective_from__lt=self.effective_to)
        return qs.filter(Q(effective_to=None) | Q(effective_to__gt=self.effective_from))

    def clean(self):
        super().clean()
        if not (self.teacher_id and self.academic_year_id and self.effective_from):
            return
        year = self.academic_year
        if (year.status not in ("active","draft") or not year.start_date <= self.effective_from <= year.end_date
                or self.effective_to and (self.effective_to <= self.effective_from
                or self.effective_to.toordinal() > year.end_date.toordinal()+1)):
            raise ValidationError("শিক্ষাবর্ষের মধ্যে সঠিক সময়সীমা দিন।")
        person = self.teacher.staff
        if person.status != "active" or not person.appointments.filter(
                effective_from__lte=self.effective_from, effective_to=None).exists():
            raise ValidationError("শিক্ষকের কার্যকর নিয়োগ প্রয়োজন।")
        self.validate_schedule()


class Workload(TeachingPolicy):
    max_daily_periods = models.PositiveSmallIntegerField("দৈনিক সর্বোচ্চ পিরিয়ড")
    max_weekly_periods = models.PositiveSmallIntegerField("সাপ্তাহিক সর্বোচ্চ পিরিয়ড")

    class Meta:
        db_table = "teacher_workload_policies"
        constraints = [models.CheckConstraint(condition=Q(max_daily_periods__gt=0,
            max_weekly_periods__gte=F("max_daily_periods"), effective_to__gt=F("effective_from")),
            name="valid_workload_limits")]

    def validate_schedule(self):
        if self.conflicts().exists():
            raise ValidationError("এই সময়ে শিক্ষকের পিরিয়ড সীমা ইতিমধ্যে নির্ধারিত।")


class Availability(TeachingPolicy):
    weekday = models.PositiveSmallIntegerField("বার", choices=list(enumerate(
        ["সোমবার","মঙ্গলবার","বুধবার","বৃহস্পতিবার","শুক্রবার","শনিবার","রবিবার"])))
    start_time = models.TimeField("শুরু")
    end_time = models.TimeField("শেষ")
    availability_type = models.CharField("ধরন", max_length=20,
        choices=[("available","সময় আছে"),("unavailable","সময় নেই")])
    revision = models.PositiveBigIntegerField(default=1)

    class Meta:
        db_table = "teacher_availability"
        constraints = [models.CheckConstraint(condition=Q(weekday__lte=6, end_time__gt=F("start_time"),
            effective_to__gt=F("effective_from")), name="valid_teacher_times")]

    def validate_schedule(self):
        from schools.models import WorkingDay
        if self.weekday is None or not self.start_time or not self.end_time:
            return
        days = dict(WorkingDay.objects.filter(school_id=self.school_id, academic_year=self.academic_year)
                    .values_list("weekday","is_working"))
        start = self.effective_from.toordinal() + (self.weekday - self.effective_from.weekday()) % 7
        end = self.effective_to.toordinal() if self.effective_to else self.academic_year.end_date.toordinal()+1
        if len(days) != 7 or not days.get(self.weekday) or start >= end:
            raise ValidationError("শিক্ষাপঞ্জি অনুযায়ী কর্মদিবস নির্বাচন করুন।")
        if self.conflicts().filter(weekday=self.weekday, start_time__lt=self.end_time, end_time__gt=self.start_time).exists():
            raise ValidationError("এই সময়ে শিক্ষকের অন্য সময়সীমা রয়েছে।")
