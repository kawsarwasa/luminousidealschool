"""Versioned curriculum and syllabus decisions under the operator transaction."""
import hashlib

from django.core.exceptions import PermissionDenied, ValidationError

from accounts.access import require
from accounts.models import CriticalEvent
from core.office import trace
from schools.workflow import canonical
from .models import Chapter, Curriculum, CurriculumSubject, Review, Syllabus, SyllabusChapter, SyllabusTopic, Topic


def editable(version):
    if version.status != "draft":
        raise ValidationError("শুধু খসড়া সম্পাদনা করা যাবে।")


def series(obj):
    return Syllabus.objects.filter(school_id=obj.school_id, academic_year_id=obj.academic_year_id,
                                   curriculum_subject_id=obj.curriculum_subject_id, title=obj.title)


def attach(request, obj, chapters, topics):
    allowed = obj.curriculum_subject_id
    if not chapters and not topics:
        raise ValidationError("অন্তত একটি অধ্যায় বা পাঠ নির্বাচন করুন।")
    if chapters:
        require(request, "M13:select_chapters")
    if topics:
        require(request, "M13:select_topics")
    if any(c.curriculum_subject_id != allowed or c.school_id != obj.school_id for c in chapters):
        raise ValidationError("অধ্যায়টি নির্বাচিত বিষয়ের নয়।")
    for t in topics:
        if t.chapter.curriculum_subject_id != allowed or t.school_id != obj.school_id:
            raise ValidationError("পাঠটি নির্বাচিত বিষয়ের নয়।")
        if t.chapter_id in {c.pk for c in chapters}:
            raise ValidationError("পুরো অধ্যায় নিলে তার অন্তর্ভুক্ত পাঠ আবার নির্বাচন করবেন না।")
    for c in chapters:
        SyllabusChapter.objects.create(school=request.school, syllabus=obj, chapter=c)
    for t in topics:
        SyllabusTopic.objects.create(school=request.school, syllabus=obj, topic=t)


def create_syllabus(request, obj, chapters, topics):
    require(request, "M13:create_syllabus_draft", "M13:save_syllabus_draft")
    previous = series(obj).order_by("-version").first()
    if previous:
        require(request, "M13:create_new_syllabus_version")
        if previous.status not in ("published", "superseded"):
            raise ValidationError("এই শিরোনামের একটি সংস্করণ এখনও প্রকাশের অপেক্ষায় আছে।")
        obj.parent_version = previous
        obj.version = previous.version + 1
    obj.full_clean()
    obj.save()
    attach(request, obj, chapters, topics)
    trace(request, "M13:create_syllabus_draft", obj, ["title", "version", "chapters", "topics"])


def add_part(request, part, permission):
    if isinstance(part, CurriculumSubject):
        root = part.curriculum
    elif isinstance(part, Chapter):
        root = part.curriculum_subject.curriculum
    else:
        root = part.chapter.curriculum_subject.curriculum
    editable(root)
    part.full_clean()
    part.save()
    root.revision += 1
    root.save(update_fields=["revision", "updated_at"])
    trace(request, permission, part, ["created"])
    trace(request, permission, root, ["revision"])


def clone(request, obj, version):
    require(request, "M13:clone_curriculum_to_new_version")
    if obj.status != "approved" or not version:
        raise ValidationError("অনুমোদিত শিক্ষাক্রমের নতুন সংস্করণের নাম দিন।")
    result = Curriculum(school=request.school, name=obj.name, version=version, medium=obj.medium, parent_version=obj)
    result.full_clean()
    result.save()
    for old in obj.links.all():
        item = CurriculumSubject(school=request.school, curriculum=result, grade=old.grade, subject=old.subject)
        item.full_clean()
        item.save()
        for c in old.chapters.all():
            new = Chapter.objects.create(school=request.school, curriculum_subject=item, chapter_no=c.chapter_no,
                                         title=c.title, sort_order=c.sort_order)
            Topic.objects.bulk_create([Topic(school=request.school, chapter=new, title=t.title,
                                             sort_order=t.sort_order) for t in c.topics.all()])
    trace(request, "M13:clone_curriculum_to_new_version", result, ["parent_version", "version"])
    return result


def fingerprint(obj):
    obj.full_clean()
    data = [obj.school_id, obj.pk, obj.revision, obj.version, obj.parent_version_id]
    if isinstance(obj, Curriculum):
        data.extend([obj.name, obj.medium_id])
        links = list(obj.links.order_by("pk").prefetch_related("chapters__topics"))
        if not links:
            raise ValidationError("শিক্ষাক্রমে অন্তত একটি বিষয় যুক্ত করুন।")
        for link in links:
            link.full_clean()
            chapters = list(link.chapters.all())
            if not chapters:
                raise ValidationError("প্রতিটি বিষয়ের অধ্যায় যুক্ত করুন।")
            data.append([link.pk, link.grade_id, link.subject_id, [
                [c.pk, c.chapter_no, c.title, c.sort_order,
                 [[t.pk, t.title, t.sort_order] for t in c.topics.all()]] for c in chapters]])
    else:
        if obj.academic_year.status not in ("draft", "active"):
            raise ValidationError("সিলেবাসের শিক্ষাবর্ষটি বন্ধ আছে।")
        parent = obj.curriculum_subject.curriculum
        if parent.review_fingerprint != fingerprint(parent):
            raise ValidationError("শিক্ষাক্রমের পর্যালোচিত তথ্য বদলেছে।")
        full = list(obj.full_chapters.order_by("chapter_id").select_related("chapter"))
        partial = list(obj.partial_topics.order_by("topic_id").select_related("topic__chapter"))
        if (not (full or partial)
            or any(c.chapter.curriculum_subject_id != obj.curriculum_subject_id for c in full)
            or any(t.topic.chapter.curriculum_subject_id != obj.curriculum_subject_id for t in partial)
            or {c.chapter_id for c in full} & {t.topic.chapter_id for t in partial}):
            raise ValidationError("সিলেবাসের অধ্যায় ও পাঠ যাচাই করুন।")
        data.extend([obj.title, obj.academic_year_id, obj.curriculum_subject_id, parent.review_fingerprint,
                     [c.chapter_id for c in full], [t.topic_id for t in partial]])
    return hashlib.sha256(canonical(data).encode()).hexdigest()


def decide(request, obj, action, reason):
    syllabus = isinstance(obj, Syllabus)
    kind = "syllabus" if syllabus else "curriculum"
    transitions = {
        "submit": ("draft", "review", "submit_exact_version_for_review"),
        "approve": ("review", "approved", "approve_" + kind),
        "reject": ("review", "draft", "reject_" + kind),
    }
    if syllabus:
        transitions["publish"] = ("approved", "published", "publish_approved_syllabus")
    if action not in transitions:
        raise PermissionDenied
    old, new, verb = transitions[action]
    require(request, "M13:" + verb, critical=action in ("approve", "publish"))
    if obj.status != old:
        raise ValidationError("অবস্থা বদলেছে। আবার যাচাই করুন।")
    if action in ("approve", "reject"):
        require(request, "M13:review_"+kind)
    if len(reason) > 1000 or (action == "reject" and not reason):
        raise ValidationError("ফেরত দেওয়ার কারণ লিখুন। সর্বোচ্চ ১০০০ অক্ষর।")
    digest = fingerprint(obj)
    if action != "submit" and (obj.review_fingerprint != digest or request.POST.get("fingerprint") != digest):
        raise ValidationError("জমা দেওয়ার পর তথ্য পরিবর্তিত হয়েছে।")
    evidence = Review.objects.filter(school=request.school, **{kind: obj},
                                     reviewed_revision=obj.revision, fingerprint=digest)
    if action in ("approve", "reject"):
        submit = evidence.filter(decision="submit").first()
        author = CriticalEvent.objects.filter(school=request.school, module_code="M13",
            object_id=obj.pk, actor=request.user).exclude(action__startswith="reject_").exists()
        if not submit or submit.reviewed_by_id == request.user.pk or author:
            raise PermissionDenied
    if action == "publish":
        if not evidence.filter(decision="approve").exists():
            raise PermissionDenied
        current = series(obj).select_for_update().filter(status="published").first()
        if current:
            require(request, "M13:supersede_published_syllabus")
            if current.version >= obj.version or current.pk != obj.parent_version_id:
                raise ValidationError("বর্তমান প্রকাশিত সংস্করণ বদলেছে।")
            current.status = "superseded"
            current.save(update_fields=["status", "updated_at"])
            trace(request, "M13:supersede_published_syllabus", current, ["status"])
    Review.objects.create(school=request.school, entity_kind=kind, **{kind: obj}, reviewed_by=request.user,
                          reviewed_revision=obj.revision, fingerprint=digest, decision=action, reason=reason)
    if action == "reject":
        obj.revision += 1
    obj.status = new
    obj.review_fingerprint = None if action == "reject" else digest
    obj.save()
    event = "SyllabusVersionPublished" if action == "publish" else ("CurriculumVersionChanged" if not syllabus else None)
    trace(request, "M13:" + verb, obj, ["status", "revision"], event)
