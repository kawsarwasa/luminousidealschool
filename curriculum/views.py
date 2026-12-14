from django.contrib import messages
from django.core.exceptions import PermissionDenied, ValidationError
from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from accounts.access import operator, require
from core.office import form_for, check_revision, trace
from schools.navigation import menu
from . import services
from .models import Chapter, Curriculum, CurriculumSubject, Review, Syllabus, Topic


FORMS = {
    "curriculum": (Curriculum, "create_curriculum_version", ("name", "version", "medium"), {}, "শিক্ষাক্রম"),
    "subjects": (CurriculumSubject, "add_curriculum_subject_mapping", ("curriculum", "grade", "subject"),
                 {"curriculum": {"status": "draft"}}, "শ্রেণি ও বিষয়"),
    "chapters": (Chapter, "add_chapter", ("curriculum_subject", "chapter_no", "title", "sort_order"),
                 {"curriculum_subject": {"curriculum__status": "draft"}}, "অধ্যায়"),
    "topics": (Topic, "add_topic", ("chapter", "title", "sort_order"),
               {"chapter": {"curriculum_subject__curriculum__status": "draft"}}, "পাঠ"),
    "syllabus": (Syllabus, "create_syllabus_draft", ("academic_year", "curriculum_subject", "title"),
                 {"curriculum_subject": {"curriculum__status": "approved"}}, "সিলেবাস"),
}


def selections(request):
    def chosen(model, field):
        ids = set(request.POST.getlist(field))
        selected = list(model.objects.filter(school=request.school, pk__in=ids))
        if len(selected) != len(ids):
            raise PermissionDenied
        return selected
    return chosen(Chapter, "chapters"), chosen(Topic, "topics")


@require_http_methods(["GET", "POST"])
@operator
def builder(request, page):
    require(request, "M13:curriculum_hierarchy_report")
    if page not in FORMS:
        raise PermissionDenied
    model, verb, fields, filters, title = FORMS[page]
    permission = "M13:" + verb
    form = None
    if page == "syllabus":
        require(request, "M13:preview_syllabus")
    if permission in request.grants:
        form = form_for(request, model, fields, filters=filters)
    if request.method == "POST":
        require(request, permission)
        if form.is_valid():
            try:
                with transaction.atomic():
                    obj = form.save(commit=False)
                    if page == "curriculum":
                        obj.full_clean()
                        obj.save()
                        trace(request, permission, obj, fields)
                    elif page == "syllabus":
                        services.create_syllabus(request, obj, *selections(request))
                    else:
                        services.add_part(request, obj, permission)
                messages.success(request, "খসড়া সংরক্ষণ হয়েছে।")
                return redirect("builder", page=page)
            except ValidationError as exc:
                form.add_error(None, " ".join(exc.messages))
            except IntegrityError:
                form.add_error(None, "এই তথ্য আগে থেকেই আছে।")
    ctx = dict(title=title, form=form, page=page, menu=menu(request), kind="syllabus" if page == "syllabus" else "curriculum",
               tabs=[(k, v[-1]) for k, v in FORMS.items()
                     if k != "syllabus" or "M13:preview_syllabus" in request.grants])
    if page == "syllabus":
        ctx["docs"] = Syllabus.objects.filter(school=request.school).select_related("academic_year").order_by("-created_at")
        ctx["choices"] = CurriculumSubject.objects.filter(school=request.school,
            curriculum__status="approved").select_related("grade", "subject", "curriculum__medium").prefetch_related("chapters__topics")
    else:
        ctx["docs"] = Curriculum.objects.filter(school=request.school).select_related("medium").order_by("-created_at")
    return render(request, "curriculum/list.html", ctx)


@require_http_methods(["GET", "POST"])
@operator
def detail(request, kind, pk):
    require(request, "M13:curriculum_hierarchy_report", "M13:read_version_history")
    if kind not in ("curriculum", "syllabus"):
        raise PermissionDenied
    syllabus = kind == "syllabus"
    if syllabus:
        require(request, "M13:preview_syllabus")
    model = Syllabus if syllabus else Curriculum
    obj = get_object_or_404(model.objects.select_for_update(), pk=pk, school=request.school)
    error = None
    if request.method == "POST":
        try:
            with transaction.atomic():
                check_revision(request, obj)
                action = request.POST.get("action")
                if action == "clone" and not syllabus:
                    obj = services.clone(request, obj, request.POST.get("version", "").strip())
                elif action == "revise" and syllabus:
                    services.editable(obj)
                    require(request, "M13:save_syllabus_draft", "M13:select_chapters", "M13:select_topics")
                    obj.full_chapters.all().delete()
                    obj.partial_topics.all().delete()
                    services.attach(request, obj, *selections(request))
                    obj.revision += 1
                    obj.save()
                    trace(request, "M13:save_syllabus_draft", obj, ["chapters", "topics"])
                else:
                    services.decide(request, obj, action, request.POST.get("reason", "").strip())
            messages.success(request, "পরিবর্তন সংরক্ষণ হয়েছে।")
            return redirect("version", kind=kind, pk=obj.pk)
        except (ValidationError, IntegrityError) as exc:
            obj.refresh_from_db()
            error = " ".join(exc.messages) if isinstance(exc, ValidationError) else "সংস্করণ আগে থেকেই আছে।"
    ctx = dict(title=str(obj), item=obj, kind=kind, menu=menu(request), error=error, grants=request.grants,
               history=Review.objects.filter(school=request.school, **{kind: obj}).order_by("-reviewed_at"),
               can_review="M13:review_"+kind in request.grants,
               can_approve="M13:approve_"+kind in request.grants, can_reject="M13:reject_"+kind in request.grants)
    if syllabus:
        ctx.update(choices=[obj.curriculum_subject], selected=set(obj.full_chapters.values_list("chapter_id", flat=True)),
                   partial=set(obj.partial_topics.values_list("topic_id", flat=True)))
    else:
        ctx["links"] = obj.links.select_related("grade", "subject").prefetch_related("chapters__topics")
    return render(request, "curriculum/detail.html", ctx)
