"""Document-free public intake. Enabled only for explicit school sessions."""
from datetime import timedelta
from ipaddress import ip_address
import secrets
from types import SimpleNamespace

from django import forms
from django.conf import settings
from django.core.exceptions import PermissionDenied, ValidationError
from django.db import IntegrityError, transaction
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, render
from django.utils import timezone
from django.utils.crypto import constant_time_compare, salted_hmac
from django.views.decorators.cache import never_cache
from django.views.decorators.debug import sensitive_post_parameters
from django.views.decorators.http import require_http_methods

from accounts.access import lock_policy
from cms.services import visible
from core.office import trace
from schools.context import deployed_school
from students.forms import Registration
from students.services import digest
from .models import PublicRate, Session, SubmissionEvidence, TrackingToken
from .services import accepting, create_application


def config():
    values = getattr(settings,"ONLINE_ADMISSION",{})
    if (not isinstance(values,dict) or not isinstance(values.get("sessions"),dict)
            or values.get("requires_files") is not False or not values.get("declaration")
            or any(type(values.get(k)) is not int or values[k] < 1
                   for k in ("submit_per_minute","track_per_minute","tracking_hours"))):
        return None
    return values


def open_sessions(school_id):
    values = config()
    if not school_id or not values:
        return Session.objects.none()
    today = timezone.localdate()
    return Session.objects.filter(school_id=school_id, status="open",start_date__lte=today,end_date__gte=today,
        academic_year__status="active",academic_year__start_date__lte=today,academic_year__end_date__gte=today,
        pk__in=[k for k,enabled in values["sessions"].items() if enabled is True],
        quotas__class_section__status="active", quotas__seat_limit__gt=0).distinct().order_by("start_date","id")


def declaration(school_id):
    values = config()
    if values and school_id:
        return visible(school_id).filter(content_type="admission",slug=values["declaration"]).first()


def hashed(label, value):
    return salted_hmac("admission."+label,value,algorithm="sha256").hexdigest()


@transaction.atomic
def allowed(request,school,action):
    try:
        peer = str(ip_address(request.META["REMOTE_ADDR"]))
    except (KeyError,ValueError):
        return False
    minute = int(timezone.now().timestamp())//60
    PublicRate.objects.filter(school=school,minute__lt=minute-1).delete()
    count,_ = PublicRate.objects.select_for_update().get_or_create(school=school,
        context_digest=hashed(action,peer),minute=minute)
    if count.attempted >= config()[action+"_per_minute"]:
        return False
    count.attempted += 1
    count.save(update_fields=["attempted","updated_at"])
    return True


def issue(app):
    secret = secrets.token_urlsafe(32)
    TrackingToken.objects.create(school=app.school,application=app,token_hash=hashed("token",secret),
        expires_at=timezone.now()+timedelta(hours=config()["tracking_hours"]))
    return secret


@transaction.atomic
def submit(school, session, data):
    policy = lock_policy()
    if policy.school_id != school.pk:
        raise PermissionDenied
    selected = Session.objects.select_for_update().get(pk=session.pk,school=school)
    published = declaration(school.pk)
    if (not published or data["declaration"] != published.published_version_id or not data["accept"]
            or not accepting(selected) or not open_sessions(school.pk).filter(pk=selected.pk).exists()):
        raise ValidationError("ভর্তির শর্ত বা সেশন পরিবর্তিত হয়েছে। পেজটি আবার খুলুন।")
    evidence = dict(school=school,operation_reference=data["operation"])
    fingerprint = digest(dict(data,session=selected.pk))
    previous = SubmissionEvidence.objects.filter(**evidence).first()
    if previous:
        if not constant_time_compare(previous.request_fingerprint,fingerprint):
            raise ValidationError("একই অনুরোধে তথ্য পরিবর্তন করা যাবে না।")
        return previous.application.application_no, None
    app = create_application(school,selected,data,source="ONLINE",status="submitted",
                             declaration_accepted=True,submitted_at=timezone.now())
    SubmissionEvidence.objects.create(**evidence,application=app,application_revision=app.revision,
        declaration_version_ref=str(data["declaration"]),request_fingerprint=fingerprint)
    secret = issue(app)
    trace(SimpleNamespace(school=school,user=None),"M11:submit_atomic_online_application",app,
          ["source","status","declaration_accepted"],"AdmissionApplicationSubmitted")
    return app.application_no,secret


def result(request,**context):
    response = render(request,"admissions/public.html",context)
    response["Referrer-Policy"] = "same-origin"
    response["X-Robots-Tag"] = "noindex, nofollow"
    return response


@never_cache
@sensitive_post_parameters()
@require_http_methods(["GET","POST"])
def apply(request,pk=None):
    if not config():
        raise Http404
    school = deployed_school()
    if request.method == "POST" and not allowed(request,school,"submit"):
        return HttpResponse("কিছুক্ষণ পর আবার চেষ্টা করুন।",status=429)
    terms = declaration(school.pk)
    sessions = open_sessions(school.pk)
    if not pk:
        return result(request,sessions=sessions if terms else [],choose=True)
    if not terms:
        raise Http404
    session = get_object_or_404(sessions,pk=pk)
    request.school,request.grants = school,frozenset()
    places = session.quotas.filter(seat_limit__gt=0).values_list("class_section_id",flat=True)
    form = Registration(request,places=places)
    del form.fields["roll"]
    form.fields["declaration"] = forms.UUIDField(initial=terms.published_version_id,widget=forms.HiddenInput)
    form.fields["accept"] = forms.BooleanField(label="উপরের শর্তগুলো পড়েছি এবং সম্মত আছি।")
    if request.method == "POST":
        if request.FILES or set(request.POST)-set(form.fields)-{"csrfmiddlewaretoken"}:
            return HttpResponse("অননুমোদিত তথ্য।",status=400)
        if form.is_valid():
            try:
                reference,secret = submit(school,session,form.cleaned_data)
                return result(request,reference=reference,secret=secret)
            except ValidationError as exc:
                form.add_error(None," ".join(exc.messages))
            except IntegrityError:
                form.add_error(None,"আবেদন জমা হয়নি। তথ্য যাচাই করুন।")
    return result(request,form=form,session=session,terms=terms.published_version.content_snapshot["bn"])


PUBLIC_STATUS = {
    "submitted":"আবেদন গ্রহণ করা হয়েছে", "under_review":"যাচাই চলছে", "verified":"যাচাই চলছে",
    "returned":"স্কুল অফিসে যোগাযোগ করুন", "approved":"অনুমোদিত, চূড়ান্ত ভর্তি বাকি",
    "confirmed":"ভর্তি নিশ্চিত হয়েছে", "rejected":"আবেদন গৃহীত হয়নি",
    "cancelled":"আবেদন বাতিল হয়েছে", "reversed":"স্কুল অফিসে যোগাযোগ করুন",
}


@never_cache
@sensitive_post_parameters()
@require_http_methods(["GET","POST"])
def track(request):
    if not config():
        raise Http404
    school = deployed_school()
    error = None
    if request.method == "POST":
        if not allowed(request,school,"track"):
            return HttpResponse("কিছুক্ষণ পর আবার চেষ্টা করুন।",status=429)
        reference = request.POST.get("reference","").strip().upper()
        secret = request.POST.get("secret","").strip()
        proof = hashed("token",secret[:100])
        token = TrackingToken.objects.filter(school=school, application__school=school,
            application__application_no=reference[:40], application__source="ONLINE",
            revoked_at=None,expires_at__gt=timezone.now()).select_related("application").first()
        valid = constant_time_compare(token.token_hash if token else "0"*64,proof)
        if valid and token and len(reference)<=40 and len(secret)<=100:
            return result(request,tracked=reference,status=PUBLIC_STATUS.get(token.application.status,"স্কুল অফিসে যোগাযোগ করুন"))
        error = "আবেদন নম্বর ও গোপন কোড যাচাই করা যায়নি।"
    return result(request,track=True,error=error)
