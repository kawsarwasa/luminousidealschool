from datetime import date
from types import SimpleNamespace

from django.core.exceptions import PermissionDenied, ValidationError
from django.db import transaction
from django.db.models import F, Q
from django.urls import reverse
from django.utils import timezone
from django.utils.formats import date_format

from accounts.access import lock_policy, require, school_grants
from core.office import trace
from .models import Item, Schedule, TYPES, Version


def visible(school_id):
    now = timezone.now()
    return Item.objects.filter(Q(published_expires_at=None) | Q(published_expires_at__gt=now),
        school_id=school_id, publication_status="published", published_at__lte=now,
        published_version__school_id=school_id, published_version__content_item_id=F("id")
    ).select_related("published_version").order_by("-published_at","id")


def project(item, lang):
    data = item.published_version.content_snapshot
    selected = data.get(lang) or data["bn"]
    stamp = date.fromisoformat(data["date"]) if data.get("date") else timezone.localdate(item.published_at)
    route = "website:article_en" if lang == "en" else "website:article"
    return dict(title=selected["title"], text=selected["text"], day=stamp.strftime("%d"),
                month=date_format(stamp,"M"), date=stamp, url=reverse(route, args=[item.slug]))


def published(school_id, kind, lang, limit):
    if not school_id:
        return []
    return [project(item,lang) for item in visible(school_id).filter(content_type=kind)[:limit]]


def author_action(kind, editing=False):
    grant = TYPES[kind][1]
    return "M02:" + ("edit_page" if editing and grant == "create_page" else grant)


def check_revision(item, revision):
    if str(item.revision) != revision:
        raise ValidationError("প্রকাশনার সংস্করণ বদলেছে। আবার খুলুন।")


def save_draft(request, item, data):
    kind = data["kind"]
    require(request, "M02:save_content_draft", author_action(kind, item is not None))
    if item:
        check_revision(item, request.POST.get("revision"))
        if item.content_type != kind or item.slug != data["slug"]:
            raise PermissionDenied
        if item.schedules.filter(execution_status="pending").exists():
            raise ValidationError("আগে নির্ধারিত প্রকাশ বাতিল করুন।")
        item.revision += 1
    else:
        item = Item.objects.create(school=request.school, content_type=kind, slug=data["slug"], created_by=request.user)
    snapshot = {"bn":{"title":data["title_bn"],"text":data["text_bn"]},
                "date":data["date"].isoformat() if data.get("date") else None}
    if data.get("title_en"):
        require(request,"M02:multilingual_content")
        snapshot["en"] = {"title":data["title_en"],"text":data["text_en"]}
    if kind == "testimonial":
        snapshot["consent_at"] = timezone.now().isoformat() if data.get("consent") else None
    item.draft_version = Version.objects.create(school=request.school, content_item=item,
        version_number=item.versions.count()+1, content_snapshot=snapshot, created_by=request.user,
        change_summary=data["summary"])
    item.save()
    trace(request,"M02:save_content_draft",item,["draft_version"],"ContentDraftSaved")
    return item


def may_publish(request, item):
    require(request,"M02:publish_content", "M02:preview_content")
    if item.draft_version.created_by_id == request.user.pk:
        raise PermissionDenied
    if item.content_type == "testimonial" and not item.draft_version.content_snapshot.get("consent_at"):
        raise ValidationError("প্রকাশের জন্য অভিভাবকের সম্মতি রেকর্ড করুন।")


def release(request, item, expiry):
    may_publish(request,item)
    now = timezone.now()
    if expiry and expiry <= now:
        raise ValidationError("প্রকাশের মেয়াদ শেষ।")
    item.published_version = item.draft_version
    item.publication_status = "published"
    item.published_at, item.published_expires_at = now, expiry
    item.revision += 1
    item.save()
    trace(request,"M02:publish_content",item,["published_version","published_at"],"ContentPublished")


def decide(request, item, action, dates):
    check_revision(item, request.POST.get("revision"))
    pending = item.schedules.filter(execution_status="pending").first()
    if action == "cancel":
        require(request,"M02:cancel_scheduled_publication",critical=True)
        if not pending:
            raise ValidationError("নির্ধারিত প্রকাশ নেই।")
        pending.execution_status, pending.executed_at = "cancelled", timezone.now()
        pending.save()
        verb = "cancel_scheduled_publication"
    elif pending:
        raise ValidationError("আগে নির্ধারিত প্রকাশ বাতিল করুন।")
    elif action == "unpublish":
        require(request,"M02:unpublish_content",critical=True)
        if item.publication_status != "published":
            raise ValidationError("প্রকাশিত সংস্করণ নেই।")
        item.publication_status = "unpublished"
        verb = "unpublish_content"
    elif action in ("publish","schedule"):
        require(request,"M02:publish_content",critical=True)
        may_publish(request,item)
        if action == "publish":
            return release(request,item,dates["expiry"])
        require(request,"M02:schedule_publication")
        Schedule.objects.create(school=request.school, content_item=item, version=item.draft_version,
            scheduled_at=dates["start"], expires_at=dates["expiry"], scheduled_by=request.user)
        verb = "schedule_publication"
    else:
        raise PermissionDenied
    item.revision += 1
    item.save()
    trace(request,"M02:"+verb,item,["publication_status"],"ContentPublicationChanged")


@transaction.atomic
def run_schedule(key):
    policy = lock_policy()
    job = Schedule.objects.select_for_update(of=("self",)).select_related("scheduled_by").filter(
        pk=key, school=policy.school, scheduled_at__lte=timezone.now(), execution_status="pending").first()
    if not job:
        return False
    item = Item.objects.select_for_update().get(school=policy.school, pk=job.content_item_id)
    try:
        actor = job.scheduled_by
        request = SimpleNamespace(user=actor, school=policy.school, grants=school_grants(actor,policy))
        require(request,"M02:schedule_publication")
        if item.draft_version_id != job.version_id:
            raise ValidationError("Stale version")
        release(request,item,job.expires_at)
        job.execution_status = "published"
    except (PermissionDenied,ValidationError):
        job.execution_status = "failed"
        job.failure_reason = "Publication authority, version or validity window changed"
    job.executed_at = timezone.now()
    job.save()
    return job.execution_status == "published"
