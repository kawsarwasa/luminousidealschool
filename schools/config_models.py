from django.db import models
from django.db.models import F, Q
from django.db.models.functions import Lower

from core.models import SchoolScopedModel
from .validators import nonblank

MEDIUMS = {"BN_VERSION": "বাংলা ভার্সন", "EN_VERSION": "ইংরেজি ভার্সন", "EN_MEDIUM": "ইংলিশ মিডিয়াম"}
LANGUAGES = [("bn", "বাংলা"), ("en", "English")]
DATE_FORMATS = [(v, v) for v in ("DD-MM-YYYY", "DD/MM/YYYY", "YYYY-MM-DD")]


class AcademicYear(SchoolScopedModel):
    name = models.CharField("শিক্ষাবর্ষ", max_length=40, validators=[nonblank])
    start_date = models.DateField("শুরু")
    end_date = models.DateField("শেষ")
    status = models.CharField(max_length=20, default="draft", choices=[
        ("draft", "খসড়া"), ("active", "চলতি"), ("inactive", "নিষ্ক্রিয়"), ("archived", "সংরক্ষিত")])

    class Meta:
        db_table = "academic_years"
        constraints = [
            models.UniqueConstraint(fields=["school", "id"], name="year_school_target"),
            models.UniqueConstraint("school", Lower("name"), name="unique_school_year_name"),
            models.UniqueConstraint(fields=["school"], condition=Q(status="active"), name="one_active_year"),
            models.CheckConstraint(condition=Q(start_date__lte=F("end_date")), name="ordered_academic_year"),
            models.CheckConstraint(condition=Q(status__in=["draft", "active", "inactive", "archived"]),
                                   name="valid_academic_status"),
        ]

    def __str__(self):
        return self.name


class Medium(SchoolScopedModel):
    def __str__(self):
        return self.name

    name = models.CharField(max_length=80)
    code = models.CharField(max_length=20, choices=MEDIUMS)
    is_enabled = models.BooleanField(default=True)

    class Meta:
        db_table = "school_mediums"
        constraints = [
            models.UniqueConstraint(fields=["school", "code"], name="unique_school_medium"),
            models.UniqueConstraint(fields=["school", "id"], name="medium_school_target"),
            models.CheckConstraint(condition=Q(code__in=list(MEDIUMS)), name="valid_medium"),
        ]


class SchoolSettings(SchoolScopedModel):
    default_language = models.CharField("ইন্টারফেসের ভাষা", max_length=10, choices=LANGUAGES, default="bn")
    document_language = models.CharField("নথির ভাষা", max_length=10, choices=LANGUAGES, default="bn")
    timezone = models.CharField(max_length=64, default="Asia/Dhaka", editable=False)
    date_format = models.CharField("তারিখের ধরন", max_length=20, choices=DATE_FORMATS, default="DD-MM-YYYY")
    time_format = models.CharField("সময়ের ধরন", max_length=10, choices=[("12h", "১২ ঘণ্টা"), ("24h", "২৪ ঘণ্টা")], default="12h")
    default_medium = models.ForeignKey(Medium, null=True, blank=True, on_delete=models.PROTECT)
    default_gpa_precision = models.PositiveSmallIntegerField(default=2)
    default_pass_percentage = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)

    class Meta:
        db_table = "school_settings"
        constraints = [
            models.UniqueConstraint(fields=["school"], name="one_settings_record"),
            models.CheckConstraint(condition=Q(default_language__in=["bn", "en"], document_language__in=["bn", "en"],
                time_format__in=["12h", "24h"], date_format__in=[v for v, _ in DATE_FORMATS], timezone="Asia/Dhaka"),
                name="valid_school_formats"),
        ]


class WorkingDay(SchoolScopedModel):
    academic_year = models.ForeignKey(AcademicYear, on_delete=models.PROTECT)
    weekday = models.PositiveSmallIntegerField()
    is_working = models.BooleanField()

    class Meta:
        db_table = "working_days"
        constraints = [
            models.UniqueConstraint(fields=["academic_year", "weekday"], name="one_weekday_per_year"),
            models.CheckConstraint(condition=Q(weekday__lte=6), name="weekday_range"),
        ]


class Holiday(SchoolScopedModel):
    academic_year = models.ForeignKey(AcademicYear, on_delete=models.PROTECT)
    title = models.CharField("ছুটির নাম", max_length=200, validators=[nonblank])
    start_date = models.DateField("শুরু")
    end_date = models.DateField("শেষ")
    holiday_type = models.CharField("ধরন", max_length=30)
    status = models.CharField(max_length=20, default="active")

    class Meta:
        db_table = "school_holidays"
        constraints = [
            models.CheckConstraint(condition=Q(start_date__lte=F("end_date")), name="holiday_dates"),
            models.CheckConstraint(condition=Q(status__in=["active", "cancelled"]), name="holiday_state"),
        ]


class TemplateFamily(SchoolScopedModel):
    document_type = models.CharField(max_length=30)

    class Meta:
        db_table = "document_template_families"
        constraints = [models.UniqueConstraint(fields=["school", "id", "document_type"], name="family_type_target")]


class DocumentTemplate(SchoolScopedModel):
    family = models.ForeignKey(TemplateFamily, on_delete=models.PROTECT)
    document_type = models.CharField("নথির ধরন", max_length=30)
    name = models.CharField("টেমপ্লেটের নাম", max_length=100, validators=[nonblank])
    version = models.PositiveIntegerField()
    paper_size = models.CharField("কাগজের মাপ", max_length=12)
    header = models.TextField("উপরের লেখা", max_length=2000, null=True, blank=True)
    footer = models.TextField("নিচের লেখা", max_length=2000, null=True, blank=True)
    show_logo = models.BooleanField("স্কুলের লোগো দেখান", default=True)
    layout_json = models.JSONField(null=True, blank=True)
    is_default = models.BooleanField(default=False)
    status = models.CharField(max_length=20, default="draft")

    class Meta:
        db_table = "document_templates"
        constraints = [
            models.UniqueConstraint(fields=["family", "version"], name="unique_family_version"),
            models.UniqueConstraint(fields=["school", "document_type", "name", "version"], name="unique_template_version"),
            models.UniqueConstraint(fields=["school", "document_type"], condition=Q(is_default=True), name="one_template_default"),
            models.CheckConstraint(condition=Q(is_default=False) | Q(status="active"), name="only_active_default"),
            models.CheckConstraint(condition=Q(version__gte=1), name="template_positive_version"),
        ]


class PeriodSetting(SchoolScopedModel):
    academic_year = models.ForeignKey(AcademicYear, verbose_name="শিক্ষাবর্ষ", on_delete=models.PROTECT)
    shift = models.ForeignKey("academics.Shift", verbose_name="শিফট", null=True, blank=True, on_delete=models.PROTECT)
    period_count = models.PositiveSmallIntegerField("ক্লাসের সংখ্যা")
    duration_minutes = models.PositiveSmallIntegerField("প্রতি ক্লাসের সময় (মিনিট)")
    start_time = models.TimeField("প্রথম ক্লাস")
    break_after = models.PositiveSmallIntegerField("কত ক্লাস পর বিরতি", blank=True, null=True)
    break_duration = models.PositiveSmallIntegerField("বিরতি (মিনিট)", blank=True, null=True)

    class Meta:
        db_table = "period_settings"
        constraints = [
            models.UniqueConstraint(fields=["academic_year", "shift"], name="period_per_shift", nulls_distinct=False),
            models.CheckConstraint(condition=Q(period_count__gt=0, duration_minutes__gt=0), name="period_positive"),
            models.CheckConstraint(condition=Q(break_after=None, break_duration=None) |
                Q(break_after__isnull=False, break_duration__isnull=False, break_after__gt=0,
                  break_after__lt=F("period_count"), break_duration__gt=0), name="break_in_schedule"),
        ]

    def periods(self):
        from datetime import datetime, timedelta, date
        start = datetime.combine(date.min, self.start_time)
        for i in range(1, self.period_count + 1):
            end = start + timedelta(minutes=self.duration_minutes)
            yield i, start, end
            start = end + timedelta(minutes=self.break_duration if self.break_after == i else 0)

    def clean(self):
        from django.core.exceptions import ValidationError
        if not self.academic_year_id or self.academic_year.school_id != self.school_id:
            raise ValidationError("নিজের স্কুলের শিক্ষাবর্ষ নির্বাচন করুন।")
        if self.shift_id and (self.shift.school_id != self.school_id or not self.shift.is_active):
            raise ValidationError("শিফটটি ব্যবহার করা যাবে না।")
        if not (self.period_count and self.duration_minutes and self.start_time):
            raise ValidationError("সময় ও ক্লাস সংখ্যা সঠিকভাবে লিখুন।")
        minutes = self.period_count * self.duration_minutes + (self.break_duration or 0)
        total = self.start_time.hour * 60 + self.start_time.minute + minutes
        if total >= 1440:
            raise ValidationError("ক্লাস মধ্যরাত পর্যন্ত চলতে পারে না।")
        if self.shift_id:
            end = self.shift.end_time
            if self.start_time < self.shift.start_time or (total, self.start_time.second) > (end.hour*60+end.minute, end.second):
                raise ValidationError("সব ক্লাস শিফটের মধ্যেই শেষ হতে হবে।")
