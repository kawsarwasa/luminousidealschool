from uuid import uuid4

from django import forms
from django.contrib import messages
from django.core.exceptions import PermissionDenied, ValidationError
from django.core.paginator import Paginator
from django.db import IntegrityError, transaction
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_http_methods

from accounts.access import operator, require
from core.office import form_for, trace
from schools.navigation import menu
from students.forms import Registration
from students.services import REGISTER
from .models import Application, Hold, Quota, Session
from .services import ONLINE_READ, ONLINE_REVIEW, PREPARE, prepare_online, CAPTURE, CHANGES, DETAIL, REPLAN, RETURN, accepting, save_draft, seats, transition

STATUS = {"returned":"ফেরত দেওয়া হয়েছে", "draft":"খসড়া", "open":"চলমান", "closed":"বন্ধ", "finalized":"সমাপ্ত", "submitted":"জমা হয়েছে",
          "under_review":"যাচাই চলছে", "verified":"যাচাই সম্পন্ন", "approved":"অনুমোদিত", "rejected":"প্রত্যাখ্যাত",
          "confirmed":"ভর্তি সম্পন্ন"}
LABELS = {"submit":"জমা দিন", "review":"যাচাই শুরু করুন", "verify":"যোগ্যতা, পরিচয়, কাগজপত্র ও তথ্য যাচাই করেছি",
          "approve":"অনুমোদন ও আসন সংরক্ষণ", "reject":"প্রত্যাখ্যান", "convert":"চূড়ান্ত ভর্তি নিশ্চিত করুন"}


def setup_form(request, action, bind=True):
    if action == "new" and "M10:create_admission_session" in request.grants:
        return form_for(request, Session, ("title","academic_year","start_date","end_date"),
                        filters={"academic_year":{"status":"active"}}, bind=bind)
    if action == "quota" and "M10:configure_session_seat_limits" in request.grants:
        return form_for(request, Quota, ("session","class_section","seat_limit"), bind=bind, filters={
            "session":{"status":"draft"}, "class_section":{"status":"active"}})


def setup(request, action, form):
    if form:
        obj = form.instance
        if action == "new":
            grant = "M10:create_admission_session"
        else:
            grant = "M10:configure_session_seat_limits"
            if (obj.session.academic_year_id != obj.class_section.academic_year_id
                    or obj.seat_limit > obj.class_section.capacity):
                raise ValidationError("শিক্ষাবর্ষ অথবা আসনসংখ্যা মিলছে না।")
        require(request, grant)
        obj.full_clean()
        obj.save()
    else:
        target = forms.UUIDField().clean(request.POST.get("session"))
        obj = get_object_or_404(Session.objects.select_for_update(), pk=target, school=request.school)
        operations = {"open":("draft","open","open_admission_session"),
                      "close":("open","closed","close_admission_session"),
                      "finish":("closed","finalized","close_admission_session")}
        if action not in operations:
            raise PermissionDenied
        previous, new, key = operations[action]
        grant = "M10:" + key
        require(request, grant, critical=True)
        if obj.status != previous or str(obj.revision) != request.POST.get("revision"):
            raise ValidationError("সেশন পরিবর্তিত হয়েছে।")
        if action == "open":
            if (obj.end_date < timezone.localdate() or obj.academic_year.status != "active"
                    or not obj.quotas.filter(seat_limit__gt=0).exists()):
                raise ValidationError("সক্রিয় বর্ষ, আবেদনের সময় ও কোটা যাচাই করুন।")
        if action == "close":
            obj.closed_at = timezone.now()
        if action == "finish":
            if (obj.application_set.exclude(status__in=["confirmed","rejected","cancelled","reversed"]).exists()
                    or Hold.objects.filter(session=obj, status="held", expires_at__gt=timezone.now()).exists()):
                raise ValidationError("অসম্পূর্ণ আবেদন বা সংরক্ষিত আসন রয়েছে।")
            obj.finalized_at = timezone.now()
        obj.status, obj.revision = new, obj.revision+1
        obj.save()
    trace(request, grant, obj, form.changed_data if form else ["status"], "AdmissionSessionChanged")


@operator
@require_http_methods(["GET","POST"])
def desk(request):
    require(request, "M10:view_admission_overview")
    ctx = dict(title="ভর্তি", menu=menu(request), grants=request.grants)
    action = request.POST.get("action")
    if request.method == "POST":
        try:
            with transaction.atomic():
                form = setup_form(request, action)
                if form is None or form.is_valid():
                    setup(request, action, form)
                    return redirect("admissions")
                ctx[action] = form
        except ValidationError as exc:
            ctx["error"] = " ".join(exc.messages)
        except IntegrityError:
            ctx["error"] = "পরিবর্তন গ্রহণ করা যায়নি। সেশন ও শাখা যাচাই করুন।"
    for key in ("new", "quota"):
        if key not in ctx:
            ctx[key] = setup_form(request, key, bind=False)
    sessions = Session.objects.filter(school=request.school).select_related("academic_year").order_by("-created_at")
    for row in sessions:
        row.display = STATUS.get(row.status)
        row.can_apply = accepting(row) and CAPTURE | DETAIL <= request.grants
        if "M10:view_seat_availability" in request.grants:
            row.targets = row.quotas.all()
            for target in row.targets:
                target.stats = seats(target.class_section, target)
    ctx["sessions"] = sessions
    if DETAIL <= request.grants:
        q = ctx["query"] = request.GET.get("q", "").strip()[:100]
        sources = ["MANUAL","ONLINE"] if ONLINE_READ in request.grants else ["MANUAL"]
        apps = Application.objects.filter(school=request.school,source__in=sources).select_related("profile")
        if q:
            apps = apps.filter(Q(application_no__icontains=q)|Q(profile__name_bn__icontains=q)|Q(profile__name_en__icontains=q))
        rows = ctx["items"] = Paginator(apps.order_by("-created_at","pk"), 25).get_page(request.GET.get("p"))
        for app in rows:
            app.display = STATUS.get(app.status)
    return render(request, "admissions/desk.html", ctx)


@operator
@require_http_methods(["GET","POST"])
def apply(request, pk):
    require(request, *CAPTURE, *DETAIL)
    session = get_object_or_404(Session, school=request.school, pk=pk)
    if not accepting(session):
        raise PermissionDenied
    form = Registration(request, places=session.quotas.values_list("class_section_id", flat=True), application=True)
    if form.is_valid():
        try:
            app = save_draft(request, session, form.cleaned_data)
            return redirect("application", app.pk)
        except ValidationError as exc:
            form.add_error(None, " ".join(exc.messages))
        except IntegrityError:
            form.add_error(None, "খসড়া তৈরি হয়নি। তথ্য যাচাই করুন।")
    return render(request, "admissions/detail.html", dict(title=str(session), menu=menu(request), form=form))


@operator
@require_http_methods(["GET","POST"])
def detail(request, pk):
    require(request, *DETAIL)
    sources = ["MANUAL","ONLINE"] if ONLINE_READ in request.grants else ["MANUAL"]
    app = get_object_or_404(Application, pk=pk, school=request.school, source__in=sources)
    plan = app.plans.filter(reviewed_revision=app.revision).first()
    if not plan:
        error = None
        if request.method == "POST":
            if request.POST.get("action") != "prepare" or app.source != "ONLINE":
                raise PermissionDenied
            try:
                roll = forms.IntegerField(min_value=1,max_value=2147483647,required=False).clean(request.POST.get("roll"))
                prepare_online(request,pk,request.POST.get("revision"),roll)
                return redirect("application",pk)
            except ValidationError as exc:
                error = " ".join(exc.messages)
        return render(request,"admissions/detail.html",dict(title=app.application_no,menu=menu(request),app=app,
            contact=app.contacts.get(is_primary=True),status=STATUS.get(app.status),error=error,
            can_prepare=PREPARE <= request.grants,grants=request.grants))
    error = None
    if request.method == "POST":
        try:
            transition(request, pk, request.POST.get("action"), request.POST.get("revision"),
                       request.POST.get("fingerprint"), request.POST.get("reason","").strip(),
                       forms.UUIDField().clean(request.POST.get("operation")),
                       forms.IntegerField(min_value=1, max_value=2147483647, required=False).clean(request.POST.get("roll")))
            messages.success(request, "আবেদনের অবস্থা হালনাগাদ হয়েছে।")
            return redirect("application", pk)
        except ValidationError as exc:
            error = " ".join(exc.messages)
        except IntegrityError:
            error = "তথ্য সংরক্ষিত হয়নি। আবার যাচাই করুন।"
    actions = [(key, LABELS[key]) for key,(state,_,required) in CHANGES.items()
        if app.status == state and required <= request.grants
        and (key not in ("review","verify","approve","reject") or request.user.pk != plan.reviewed_by_id)
        and (key != "convert" or REGISTER <= request.grants)]
    if (request.user.pk != plan.reviewed_by_id and RETURN <= request.grants
            and app.status in ("approved","verified","under_review")):
        actions.append(("return","সংশোধনের জন্য ফেরত দিন"))
    can_replan = (request.user.pk == plan.reviewed_by_id and REPLAN <= request.grants
                  and app.status in ("draft","submitted","returned"))
    if can_replan:
        actions.append(("replan","আজকের তারিখ ও রোল দিয়ে নতুন সংস্করণ করুন"))
    if app.source == "ONLINE" and ONLINE_REVIEW not in request.grants:
        can_replan, actions = False, []
    return render(request, "admissions/detail.html", dict(can_replan=can_replan, title=app.application_no, menu=menu(request), app=app,
        plan=plan, actions=actions, status=STATUS.get(app.status), operation=uuid4(), error=error,
        contact=app.contacts.get(is_primary=True), grants=request.grants))
