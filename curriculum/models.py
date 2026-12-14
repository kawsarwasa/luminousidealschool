import uuid

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q
from django.utils import timezone

from academics.models import ClassSubject, Scoped, OPTIONAL, label, ref, tenant_key
from core.models import SchoolScopedModel


class Version(Scoped):
    status = models.CharField(max_length=20, default="draft", editable=False)
    revision = models.PositiveBigIntegerField(default=1, editable=False)
    parent_version = ref("self", "আগের সংস্করণ", **OPTIONAL)
    review_fingerprint = models.CharField(max_length=128, editable=False, null=True)

    class Meta:
        abstract = True


class Curriculum(Version):
    name = label("শিক্ষাক্রম", 160)
    version = label("সংস্করণ", 40)
    medium = ref("schools.Medium", "মাধ্যম")

    class Meta:
        db_table = "curricula"
        constraints = [tenant_key("curricula"), models.UniqueConstraint(
            fields=["school", "name", "version", "medium"], name="curriculum_version_unique")]

    def __str__(self):
        return f"{self.name} · {self.version} · {self.medium}"


class CurriculumSubject(Scoped):
    curriculum = ref(Curriculum, "শিক্ষাক্রম", related_name="links")
    grade = ref("academics.SchoolClass", "শ্রেণি", db_column="class_id")
    subject = ref("academics.Subject", "বিষয়")

    class Meta:
        db_table = "curriculum_subjects"
        constraints = [tenant_key("curr_links"), models.UniqueConstraint(
            fields=["curriculum", "grade", "subject"], name="curriculum_subject_unique")]

    def applicable(self):
        return ClassSubject.objects.filter(school_id=self.school_id, grade_id=self.grade_id,
            subject_id=self.subject_id, medium_id=self.curriculum.medium_id, status="active",
            medium__is_enabled=True, grade__is_active=True, subject__is_active=True)

    def clean(self):
        super().clean()
        if self.curriculum_id and self.grade_id and self.subject_id and not self.applicable().exists():
            raise ValidationError("এই মাধ্যম ও শ্রেণির জন্য বিষয়টি আগে যুক্ত করুন।")

    def __str__(self):
        return f"{self.curriculum} · {self.grade} · {self.subject}"


class Chapter(Scoped):
    curriculum_subject = ref(CurriculumSubject, "শিক্ষাক্রমের বিষয়", related_name="chapters")
    chapter_no = label("অধ্যায় নম্বর", 20)
    title = label("অধ্যায়ের নাম", 200)
    sort_order = models.PositiveIntegerField("ক্রম")

    class Meta:
        db_table = "chapters"
        ordering = ["sort_order", "id"]
        constraints = [tenant_key("chapters"), models.UniqueConstraint(
            fields=["curriculum_subject", "chapter_no"], name="chapter_in_subject")]

    def __str__(self):
        return f"{self.curriculum_subject} · {self.chapter_no} · {self.title}"


class Topic(Scoped):
    chapter = ref(Chapter, "অধ্যায়", related_name="topics")
    title = label("পাঠের নাম", 200)
    sort_order = models.PositiveIntegerField("ক্রম")

    class Meta:
        db_table = "topics"
        ordering = ["sort_order", "id"]
        constraints = [tenant_key("topics"), models.UniqueConstraint(
            fields=["chapter", "title"], name="topic_in_chapter")]

    def __str__(self):
        return f"{self.chapter} · {self.title}"


SERIES = ["academic_year", "curriculum_subject", "title"]


class Syllabus(Version):
    academic_year = ref("schools.AcademicYear", "শিক্ষাবর্ষ")
    curriculum_subject = ref(CurriculumSubject, "শিক্ষাক্রমের বিষয়")
    title = label("সিলেবাসের শিরোনাম", 160)
    version = models.PositiveIntegerField(default=1, editable=False)

    class Meta:
        db_table = "syllabuses"
        constraints = [tenant_key("syllabuses"),
            models.UniqueConstraint(fields=SERIES+["version"], name="syllabus_series_version"),
            models.UniqueConstraint(fields=SERIES, condition=Q(status="published"), name="single_current_syllabus"),
            models.CheckConstraint(condition=Q(version__gte=1), name="positive_syllabus_version")]

    def clean(self):
        super().clean()
        if self.academic_year_id and self.curriculum_subject_id:
            link = self.curriculum_subject
            if link.curriculum.status != "approved" or not link.applicable().filter(academic_year=self.academic_year).exists():
                raise ValidationError("অনুমোদিত শিক্ষাক্রম ও শিক্ষাবর্ষের বিষয় মিলছে না।")

    def __str__(self):
        return f"{self.academic_year} · {self.title} · {self.version}"


class SyllabusChapter(Scoped):
    syllabus = ref(Syllabus, "সিলেবাস", related_name="full_chapters")
    chapter = ref(Chapter, "অধ্যায়")

    class Meta:
        db_table = "syllabus_chapters"
        constraints = [models.UniqueConstraint(fields=["syllabus", "chapter"], name="chapter_once")]


class SyllabusTopic(Scoped):
    syllabus = ref(Syllabus, "সিলেবাস", related_name="partial_topics")
    topic = ref(Topic, "পাঠ")

    class Meta:
        db_table = "syllabus_topics"
        constraints = [models.UniqueConstraint(fields=["syllabus", "topic"], name="topic_once")]


class Review(SchoolScopedModel):
    entity_kind = models.CharField(max_length=20)
    curriculum = ref(Curriculum, "শিক্ষাক্রম", **OPTIONAL)
    syllabus = ref(Syllabus, "সিলেবাস", **OPTIONAL)
    reviewed_revision = models.PositiveBigIntegerField()
    fingerprint = models.CharField(max_length=128)
    decision = models.CharField(max_length=30)
    reason = models.CharField(max_length=1000, **OPTIONAL)
    reviewed_by = ref(settings.AUTH_USER_MODEL, "পর্যালোচক", db_column="reviewed_by")
    reviewed_at = models.DateTimeField(default=timezone.now)
    operation_ref = models.UUIDField(default=uuid.uuid4, unique=True)

    class Meta:
        db_table = "curriculum_syllabus_reviews"
        constraints = [models.CheckConstraint(condition=(
            Q(entity_kind="curriculum", curriculum__isnull=False, syllabus=None) |
            Q(entity_kind="syllabus", syllabus__isnull=False, curriculum=None)), name="review_one_owner")]
