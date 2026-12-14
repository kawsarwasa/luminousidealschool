from calendar import Calendar, SUNDAY
from math import ceil

from django.conf import settings
from django.core.exceptions import PermissionDenied
from django.db.models import Count, Q
from django.http import Http404
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_safe

from academics.models import ClassSection
from accounts.access import operator, require
from accounts.models import CriticalEvent
from admissions.models import Application, Confirmation
from schools.models import AcademicYear, Holiday
from schools.navigation import menu
from staff.models import Teacher
from students.models import Enrollment


@never_cache
@require_safe
def entry(request):
    if request.session.get("operator") is not True:
        return redirect("login")
    try:
        return overview(request)
    except PermissionDenied:
        if not hasattr(request, "grants"):
            return redirect("login")
        raise


def distribution(rows):
    groups = list(rows.values("class_section__grade", "class_section__grade__name_bn")
                  .annotate(total=Count("student", distinct=True)).order_by("class_section__grade__level_order"))
    top = 4 * ceil(max((r["total"] for r in groups), default=1)/4)
    return dict(bars=[(r["class_section__grade__name_bn"], r["total"], round(85*r["total"]/top)) for r in groups],
                axis=range(top, -1, -(top//4)), total=rows.values("student").distinct().count())


@operator
def overview(request):
    if "M03:dashboard_overview" not in request.grants:
        return redirect("office")
    from cms.services import published
    school, grants = request.school, request.grants
    today = timezone.localdate()
    years = AcademicYear.objects.filter(school=school).exclude(status="draft").order_by("-start_date")
    year = years.filter(status="active").first()
    if request.GET.get("year"):
        require(request, "M03:academic_year_selection")
        year = next((y for y in years if str(y.pk) == request.GET["year"]), None)
        if year is None:
            raise Http404
    nav = []
    for item in menu(request):
        if item["url"].startswith(("/office/settings/", "/office/access/")):
            continue
        icon = {"students": 2, "people": 3, "academics": 4, "admissions": 8, "curriculum": 6, "cms": 10}
        nav.append((icon.get(item["url"].split("/")[2], 12), item))
    ctx = dict(grants=grants, nav=nav, year=year, today=today, school=school,
               demo=getattr(settings,"DEMO_MODE",False),
               days=list(Calendar(SUNDAY).itermonthdates(today.year, today.month)),
               notices=published(school.pk, "notice", "bn", 4))
    if "M03:academic_year_selection" in grants:
        ctx["years"] = years
    cards = ctx["cards"] = []
    if year:
        enrollments = Enrollment.objects.filter(school=school, academic_year=year)
        active = enrollments.filter(Q(effective_to=None)|Q(effective_to__gt=today),
                                    status="active", effective_from__lte=today)
        if "M03:student_statistics" in grants:
            cards.append((18,"মোট শিক্ষার্থী", enrollments.values("student").distinct().count()))
        if "M03:student_distribution" in grants:
            ctx["chart"] = distribution(active)
    if "M03:staff_statistics" in grants:
        cards.append((19,"সক্রিয় শিক্ষক",Teacher.objects.filter(school=school, staff__status="active",
            staff__joining_date__lte=today).count()))
    if year and "M03:academic_summary" in grants:
        places = ClassSection.objects.filter(school=school, academic_year=year, status="active")
        cards.append((20,"মোট শ্রেণি",places.values("grade").distinct().count()))
        if {"M03:seat_availability","M03:student_statistics"} <= grants:
            filled = dict(active.values("class_section_id").annotate(n=Count("student", distinct=True))
                          .values_list("class_section_id", "n"))
            sections = list(places.order_by("grade__level_order","section__name","id").select_related("grade","section","shift","group","medium","academic_year"))
            ctx["vacancies"] = [(p, max(0, p.capacity-filled.get(p.pk,0))) for p in sections[:6]]
    if year and "M03:admission_statistics" in grants:
        applications = Application.objects.filter(school=school, session__academic_year=year).exclude(status="draft")
        confirmed = Confirmation.objects.filter(school=school, application__in=applications,
                                                application__status="confirmed", reversed_at=None)
        cards.append((21,"নতুন ভর্তি", confirmed.filter(application__existing_student=None).count()))
        counts = applications.aggregate(total=Count("id"), approved=Count("id",filter=Q(status="approved")),
            pending=Count("id",filter=Q(status__in=["submitted","under_review","verified","returned"])))
        ctx["progress"] = [(icon, label, n, counts["total"], round(100*n/counts["total"]) if counts["total"] else None)
                           for icon,label,n in [(22,"অনুমোদিত, ভর্তি বাকি",counts["approved"]),
                                                (23,"সিদ্ধান্ত বাকি",counts["pending"])]]
        if {"M10:view_confirmed_admission","M06:view_search_students"} <= grants:
            ctx["recent"] = confirmed.select_related("student","enrollment__class_section__grade").order_by("-confirmed_at")[:5]
    if "M04:view_academic_calendar" in grants:
        ctx["holidays"] = Holiday.objects.filter(school=school, academic_year__status="active", status="active",
            end_date__gte=today).order_by("start_date")[:3]
    if "M03:recent_activity" in grants:
        names = {"M06":"শিক্ষার্থী", "M07":"শিক্ষক", "M08":"কর্মচারী", "M09":"মানবসম্পদ",
                 "M10":"ভর্তি", "M12":"একাডেমিক কাঠামো", "M13":"শিক্ষাক্রম", "M02":"ওয়েবসাইট"}
        events = CriticalEvent.objects.filter(school=school, actor=request.user, module_code__in=names).order_by("-occurred_at")
        labels = {"register_student":"শিক্ষার্থী নিবন্ধন","register_teacher":"শিক্ষক নিবন্ধন",
                  "create_academic_enrollment":"শ্রেণিতে ভর্তি","create_or_link_guardian":"অভিভাবক সংযুক্তি",
                  "assign_validate_roll":"রোল বরাদ্দ","assign_compulsory_subjects":"আবশ্যিক বিষয় বরাদ্দ",
                  "confirm_conversion":"ভর্তি নিশ্চিতকরণ","publish_content":"ওয়েবসাইটে প্রকাশ"}
        ctx["activity"] = [(labels.get(e.action,names[e.module_code]+" হালনাগাদ"), e.occurred_at) for e in events[:5]
                           if e.module_code+":"+e.action in grants]
    return render(request,"backoffice/dashboard.html",ctx)
