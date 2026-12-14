from django.db import models
from django.db.models import Q, F

from academics.models import OPTIONAL, ref, tenant_key
from core.models import SchoolScopedModel

# Label and specific authoring action, in addition to the common draft and publish actions.
TYPES = {
    "notice": ("নোটিশ", "notice_management"),
    "event": ("অনুষ্ঠান", "event_highlights"),
    "about": ("বিদ্যালয় পরিচিতি", "create_page"),
    "admission": ("ভর্তি বিজ্ঞপ্তি", "create_page"),
    "principal": ("অধ্যক্ষের বাণী", "principal_s_message"),
    "contact": ("যোগাযোগ", "create_page"),
    "facility": ("সুযোগ-সুবিধা", "facilities_management"),
    "faq": ("সাধারণ জিজ্ঞাসা", "faq_management"),
    "testimonial": ("অভিভাবকের মতামত", "testimonials"),
    "page": ("তথ্য পাতা", "create_page"),
}


class Item(SchoolScopedModel):
    content_type = models.CharField(max_length=40, choices=[(k,v[0]) for k,v in TYPES.items()])
    slug = models.SlugField(max_length=180, allow_unicode=True)
    draft_version = ref("Version", "সর্বশেষ সংস্করণ", related_name="+", **OPTIONAL)
    published_version = ref("Version", "প্রকাশিত সংস্করণ", related_name="+", **OPTIONAL)
    publication_status = models.CharField(max_length=20, default="draft")
    created_by = ref("accounts.User", "লেখক", related_name="+")
    published_at = models.DateTimeField(**OPTIONAL)
    published_expires_at = models.DateTimeField(**OPTIONAL)
    revision = models.PositiveBigIntegerField(default=1)

    class Meta:
        db_table = "cms_content_items"
        constraints = [tenant_key("cms_item"),
            models.UniqueConstraint(fields=["school","slug"], name="cms_unique_public_path"),
            models.CheckConstraint(condition=~Q(publication_status="published") |
                Q(published_at__isnull=False,published_version__isnull=False), name="cms_public_requires_version"),
            models.CheckConstraint(condition=Q(published_expires_at__gt=F("published_at")), name="cms_expiry_order")]


class Version(SchoolScopedModel):
    content_item = ref(Item, "প্রকাশনা", related_name="versions")
    version_number = models.PositiveIntegerField()
    content_snapshot = models.JSONField()
    created_by = ref("accounts.User", "লেখক", related_name="+")
    change_summary = models.TextField(**OPTIONAL)

    class Meta:
        db_table = "cms_content_versions"
        constraints = [tenant_key("cms_version"),
            models.UniqueConstraint(fields=["content_item","version_number"], name="cms_unique_revision"),
            models.UniqueConstraint(fields=["content_item","id"], name="cms_version_ownership")]


class Schedule(SchoolScopedModel):
    content_item = ref(Item,"প্রকাশনা",related_name="schedules")
    version = ref(Version,"সংস্করণ",related_name="+")
    scheduled_at = models.DateTimeField()
    expires_at = models.DateTimeField(**OPTIONAL)
    scheduled_by = ref("accounts.User","প্রকাশক",related_name="+")
    execution_status = models.CharField(max_length=20, default="pending")
    executed_at = models.DateTimeField(**OPTIONAL)
    failure_reason = models.TextField(**OPTIONAL)

    class Meta:
        db_table = "cms_publication_schedules"
        constraints = [
            models.UniqueConstraint(fields=["content_item"],condition=Q(execution_status="pending"),
                                    name="cms_one_pending_release"),
            models.CheckConstraint(condition=Q(expires_at__gt=F("scheduled_at")),name="cms_schedule_dates")]
