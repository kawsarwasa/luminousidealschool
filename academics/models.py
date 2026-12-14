from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import F, Q
from django.db.models.functions import Lower

from core.models import SchoolScopedModel
from schools.validators import nonblank


def ref(target, label, **kwargs):
    return models.ForeignKey(target, verbose_name=label, on_delete=models.PROTECT, **kwargs)


def label(title, length, **kwargs):
    return models.CharField(title, max_length=length, validators=[nonblank], **kwargs)


def unique_ci(name, field):
    return models.UniqueConstraint("school", Lower(field), name=name)


def tenant_key(table):
    return models.UniqueConstraint(fields=["school", "id"], name=table+"_tenant_key")


OPTIONAL = dict(null=True, blank=True)
CURRENT = ["active", "draft"]


class Scoped(SchoolScopedModel):
    class Meta:
        abstract = True

    def clean(self):
        super().clean()
        for field in self._meta.fields:
            if isinstance(field, models.CharField) and getattr(self, field.name):
                setattr(self, field.name, " ".join(getattr(self, field.name).split()))
            if field.many_to_one and field.name != "school" and getattr(self, field.attname):
                target = getattr(self, field.name)
                if target.school_id != self.school_id:
                    raise ValidationError("অন্য প্রতিষ্ঠানের তথ্য ব্যবহার করা যাবে না।")
                if not getattr(target, "is_active", True) or not getattr(target, "is_enabled", True):
                    raise ValidationError("নিষ্ক্রিয় তথ্য ব্যবহার করা যাবে না।")


class Master(Scoped):
    is_active = models.BooleanField(default=True, editable=False)

    class Meta:
        abstract = True

    def __str__(self):
        return self.name


class SchoolClass(Master):
    name_bn = label("শ্রেণির বাংলা নাম", 80)
    name_en = label("ইংরেজি নাম", 80, **OPTIONAL)
    class_code = label("শ্রেণির কোড", 20, **OPTIONAL)
    level_order = models.PositiveSmallIntegerField("শ্রেণির ক্রম")

    class Meta:
        db_table = "classes"
        ordering = ["level_order"]
        constraints = [tenant_key("classes"), unique_ci("class_code_ci", "class_code"),
                       models.UniqueConstraint(fields=["school", "level_order"], name="school_class_level")]

    def __str__(self):
        return self.name_bn


class Shift(Master):
    name = label("শিফট", 80)
    start_time = models.TimeField("শুরু")
    end_time = models.TimeField("শেষ")

    class Meta:
        db_table = "shifts"
        ordering = ["start_time", "name"]
        constraints = [tenant_key("shifts"), unique_ci("shift_name_ci", "name"),
                       models.CheckConstraint(condition=Q(end_time__gt=F("start_time")), name="shift_dates_order")]


class Section(Master):
    name = label("শাখা", 40)

    class Meta:
        db_table = "sections"
        ordering = ["name"]
        constraints = [tenant_key("sections"), unique_ci("section_name_ci", "name")]


class AcademicGroup(Master):
    name = label("বিভাগ", 80)
    code = label("কোড", 20, **OPTIONAL)

    class Meta:
        db_table = "academic_groups"
        ordering = ["name"]
        constraints = [tenant_key("groups"), unique_ci("group_name_ci", "name")]


class Subject(Master):
    subject_code = label("বিষয় কোড", 30)
    name_bn = label("বিষয়ের নাম", 160)
    name_en = label("ইংরেজি নাম", 160, **OPTIONAL)
    short_name = label("সংক্ষিপ্ত নাম", 40, **OPTIONAL)

    class Meta:
        db_table = "subjects"
        ordering = ["subject_code"]
        constraints = [tenant_key("subjects"), unique_ci("subject_code_ci", "subject_code")]

    def __str__(self):
        return f"{self.subject_code} · {self.name_bn}"


class Classroom(Master):
    room_code = label("কক্ষ কোড", 40)
    room_name = label("কক্ষের নাম", 100)
    capacity = models.PositiveIntegerField("ধারণক্ষমতা")
    room_type = label("কক্ষের ধরন", 30, **OPTIONAL)

    class Meta:
        db_table = "classrooms"
        ordering = ["room_code"]
        constraints = [tenant_key("classrooms"), unique_ci("room_code_ci", "room_code")]

    def __str__(self):
        return f"{self.room_code} · {self.room_name}"


class AnnualMapping(Scoped):
    academic_year = ref("schools.AcademicYear", "শিক্ষাবর্ষ")
    grade = ref(SchoolClass, "শ্রেণি", db_column="class_id")
    medium = ref("schools.Medium", "মাধ্যম")
    group = ref(AcademicGroup, "বিভাগ", **OPTIONAL)
    status = models.CharField(max_length=20, default="active", editable=False)

    class Meta:
        abstract = True

    def clean(self):
        super().clean()
        if self.academic_year_id and self.academic_year.status not in CURRENT:
            raise ValidationError("সংরক্ষিত শিক্ষাবর্ষ পরিবর্তন করা যাবে না।")

    def __str__(self):
        return " · ".join(str(x) for x in (self.academic_year, self.grade, self.medium.name, self.group) if x)


CONTEXT = ["school", "academic_year", "grade", "medium", "group"]


class ClassSection(AnnualMapping):
    section = ref(Section, "শাখা", **OPTIONAL)
    shift = ref(Shift, "শিফট", **OPTIONAL)
    capacity = models.PositiveIntegerField("আসন সংখ্যা")

    class Meta:
        db_table = "class_sections"
        constraints = [tenant_key("class_sections"), models.UniqueConstraint(
            fields=CONTEXT + ["section", "shift"], nulls_distinct=False, name="unique_section_context")]

    def __str__(self):
        return " · ".join(str(x) for x in (super().__str__(), self.section, self.shift) if x)

    def compatible(self, subject):
        return all(getattr(self, k+"_id") == getattr(subject, k+"_id") for k in CONTEXT)


class ClassSubject(AnnualMapping):
    subject = ref(Subject, "বিষয়")
    subject_type = models.CharField("বিষয়ের ধরন", max_length=20, choices=[
        ("compulsory", "আবশ্যিক"), ("optional", "ঐচ্ছিক")])
    weekly_periods = models.PositiveSmallIntegerField("সপ্তাহে ক্লাস", **OPTIONAL)
    revision = models.PositiveBigIntegerField(default=1, editable=False)

    class Meta:
        db_table = "class_subjects"
        constraints = [tenant_key("class_subjects"), models.UniqueConstraint(fields=CONTEXT + ["subject"],
            nulls_distinct=False, name="unique_subject_context"), models.CheckConstraint(
            condition=Q(subject_type__in=["compulsory", "optional"]), name="valid_subject_type")]

    def __str__(self):
        return f"{super().__str__()} · {self.subject}"
