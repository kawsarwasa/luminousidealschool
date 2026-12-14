from datetime import timedelta
from uuid import uuid5

from django.conf import settings
from django.core.exceptions import PermissionDenied, ValidationError
from django.db import transaction
from django.db.models import Q
from django.utils import timezone

from accounts.access import require
from core.identity import next_code
from core.office import trace
from students.forms import PROFILE
from students.services import check_identity, courses, digest, lock_place, occupancy, register
from .models import (AdmissionReview, Application, Confirmation, Contact, Decision, Hold, Plan,
                     Profile, Quota, Sequence, Session)


def seats(place, quota=None, exclude=None):
    held = Hold.objects.filter(school=place.school, class_section=place, status="held", expires_at__gt=timezone.now())
    if exclude:
        held = held.exclude(application=exclude)
    vacant = max(0, place.capacity - occupancy(place))
    free = max(0, vacant - held.count())
    remaining = None
    if quota:
        confirmed = Confirmation.objects.filter(school=place.school, application__session=quota.session,
            placement_plan__class_section=place, reversed_at=None).count()
        remaining = max(0, quota.seat_limit - confirmed - held.filter(session=quota.session).count())
    return dict(vacant=vacant, free=free, remaining=remaining,
                available=min(remaining, free) if quota else free)


def check_seat(place, application):
    quota = None
    if application:
        quota = Quota.objects.select_for_update().filter(school=place.school, session=application.session,
                                                       class_section=place).first()
        if not quota:
            raise ValidationError("এই শাখার জন্য কোটা নির্ধারণ করা হয়নি।")
    if not seats(place, quota, exclude=application)["available"]:
        raise ValidationError("এই শাখায় আর আসন খালি নেই।")


def grants(*actions):
    return {"M10:" + x for x in actions}


CAPTURE = grants("create_manual_application", "capture_guardian_data", "capture_student_personal_data",
                 "select_applied_academic_context", "assign_target_class_section", "assign_academic_roll")
VERIFY = grants("review_admission_eligibility", "review_application_completeness",
                "review_duplicate_identity", "verify_application_documents")
DETAIL = grants("search_admission_applications", "view_application_profile")
CONVERT = grants("review_conversion_preview", "confirm_conversion", "validate_seat_and_reserve")
REPLAN = grants("edit_unconverted_application", "assign_target_class_section", "assign_academic_roll")
RETURN = grants("review_admission_eligibility", "approve_application", "validate_seat_and_reserve")
CHANGES = {
    "submit": ("draft", "submitted", CAPTURE),
    "review": ("submitted", "under_review", VERIFY),
    "verify": ("under_review", "verified", VERIFY),
    "approve": ("verified", "approved", grants("approve_application", "validate_seat_and_reserve")),
    "reject": ("verified", "rejected", grants("reject_application")),
    "convert": ("approved", "confirmed", CONVERT),
}


def accepting(session):
    return session.status == "open" and session.start_date <= timezone.localdate() <= session.end_date


def policy():
    if not getattr(settings, "ADMISSION_MANUAL_REVIEW", False):
        raise PermissionDenied


def snapshot(app, plan):
    profile = app.profile
    contact = app.contacts.get(is_primary=True)
    fields = {k: getattr(profile, k) for k in PROFILE if k != "date_of_birth"}
    return dict(fields, date_of_birth=profile.dob, guardian_name=contact.name, guardian_phone=contact.phone,
        relationship=contact.relationship, emergency_phone=contact.emergency_phone,
        place=plan.class_section, optional=plan.optional_class_subject, roll=plan.proposed_roll, operation=app.pk)


def bound_digest(app, plan, data):
    return digest(dict(data, session=app.session_id, revision=app.revision, date=plan.effective_from,
                       admission_date=plan.admission_date, prepared_by=plan.reviewed_by_id))


@transaction.atomic
def save_draft(request, session, data):
    require(request, *CAPTURE)
    policy()
    school = request.school
    session = Session.objects.select_for_update().get(pk=session.pk, school=school)
    if not accepting(session):
        raise ValidationError("সেশন এখন আবেদন নিচ্ছে না।")
    draft_id = uuid5(school.pk, f"manual/{request.user.pk}/{data['operation']}")
    previous = Application.objects.filter(school=school, id=draft_id, source="MANUAL").first()
    if previous:
        original = previous.plans.get(reviewed_revision=1)
        actual = snapshot(previous, original)
        if previous.session_id != session.pk or digest(actual) != digest(
                {k: draft_id if k == "operation" else data.get(k) for k in actual}):
            raise ValidationError("একই অনুরোধে তথ্য পরিবর্তন করা যাবে না।")
        return previous
    app = create_application(school,session,data,id=draft_id,source="MANUAL")
    create_plan(app,request.user,data["place"],data.get("optional"),data["roll"])
    trace(request, "M10:create_manual_application", app, ["status"], "AdmissionApplicationCreated")
    return app


def create_application(school,session,data,**identity):
    number = next_code(Sequence, school, "ADM")
    place = lock_place(school, data["place"].pk)
    if place.academic_year_id != session.academic_year_id or not session.quotas.filter(class_section=place).exists():
        raise ValidationError("সঠিক সেশন ও শাখা নির্বাচন করুন।")
    optional = data.get("optional")
    courses(place, optional)
    app = Application.objects.create(school=school, session=session, application_no=number, **identity,
        applied_class=place.grade, medium=place.medium, shift=place.shift, preferred_section=place.section,
        preferred_group=place.group, preferred_optional_subject=optional.subject if optional else None)
    common = dict(school=school, application=app)
    Profile.objects.create(**common, dob=data["date_of_birth"],
                           **{k:data[k] for k in PROFILE if k != "date_of_birth"})
    Contact.objects.create(**common, name=data["guardian_name"], phone=data["guardian_phone"],
        relationship=data["relationship"], is_emergency_contact=bool(data["emergency_phone"]),
        emergency_phone=data["emergency_phone"])
    return app


def create_plan(app,actor,place,optional,roll):
    today = timezone.localdate()
    plan = Plan(school=app.school, application=app, reviewed_revision=app.revision, reviewed_by=actor,
        class_section=place, effective_from=today, admission_date=today, optional_class_subject=optional,
        roll_mode="manual" if roll else "auto", proposed_roll=roll)
    plan.fingerprint = bound_digest(app, plan, snapshot(app, plan))
    plan.save()
    return plan


ONLINE_READ = "M11:find_online_applications"
ONLINE_REVIEW = "M11:review_and_verify_application"
PREPARE = {ONLINE_READ, ONLINE_REVIEW, "M10:assign_target_class_section", "M10:assign_academic_roll"}


@transaction.atomic
def prepare_online(request,pk,revision,roll):
    require(request,*DETAIL,*PREPARE)
    policy()
    app = Application.objects.select_for_update().get(pk=pk,school=request.school,source="ONLINE")
    if (app.status != "submitted" or app.session.status not in ("open","closed")
            or app.plans.exists() or str(app.revision) != revision
            or not app.declaration_accepted or not app.declarations.filter(application_revision=app.revision).exists()):
        raise ValidationError("এই আবেদন থেকে বিন্যাস তৈরি করা যাচ্ছে না।")
    quota = app.session.quotas.filter(school=request.school, class_section__grade=app.applied_class,
        class_section__medium=app.medium, class_section__section=app.preferred_section, class_section__shift=app.shift,
        class_section__group=app.preferred_group, class_section__academic_year=app.session.academic_year).first()
    if not quota:
        raise ValidationError("আবেদনের জন্য শাখা পাওয়া যায়নি।")
    place = lock_place(request.school,quota.class_section_id)
    courses(place,None)
    create_plan(app,request.user,place,None,roll)
    trace(request,"M10:assign_target_class_section",app,["class_section"],"AdmissionPlacementPrepared")


def verify_identity(app, data):
    check_identity(app.school, data)
    match = Q(dob=data["date_of_birth"]) & (Q(name_bn__iexact=data["name_bn"]) | Q(name_en__iexact=data["name_en"]))
    if data["birth_registration_no"]:
        match |= Q(birth_registration_no=data["birth_registration_no"])
    if Profile.objects.filter(match, school=app.school, application__status__in=(
            "submitted","under_review","verified","approved","confirmed")).exclude(application=app).exists():
        raise ValidationError("সম্ভাব্য সদৃশ আবেদন। পরিচয় যাচাই প্রয়োজন।")


def approve(request, app, plan, data):
    hours = getattr(settings, "ADMISSION_HOLD_HOURS", None)
    if type(hours) is not int or not 1 <= hours <= 8760:
        raise ValidationError("আসন সংরক্ষণের সময়সীমা নির্ধারিত নেই।")
    verify_identity(app, data)
    place = lock_place(app.school, plan.class_section_id)
    check_seat(place, app)
    courses(place, data["optional"])
    Hold.objects.create(school=app.school, application=app, class_section=place, session=app.session,
        placement_plan=plan, reviewed_revision=app.revision, expires_at=timezone.now()+timedelta(hours=hours))


def convert(request, app, plan, data):
    if not app.decisions.filter(decision="approved", reviewed_revision=app.revision).exists():
        raise ValidationError("অনুমোদন পাওয়া যায়নি।")
    receipt = register(request, data, app)
    now = timezone.now()
    hold = Hold.objects.select_for_update().filter(application=app, school=app.school, placement_plan=plan,
                                                  reviewed_revision=app.revision, status="held").first()
    if hold:
        if hold.expires_at > now:
            hold.status, hold.consumed_at = "consumed", now
        else:
            hold.status, hold.released_at = "expired", now
        hold.save()
    app.admission_date = plan.admission_date
    Confirmation.objects.create(school=app.school, application=app, placement_plan=plan, reviewed_revision=app.revision,
        request_fingerprint=plan.fingerprint, student=receipt.student, enrollment=receipt.enrollment,
        confirmation_snapshot=dict(code=receipt.student.student_code, roll=receipt.enrollment.roll_no,
                                   admission_date=app.admission_date.isoformat()))


def return_plan(request, app, plan, reason, operation):
    require(request, *RETURN, critical=True)
    if request.user.pk == plan.reviewed_by_id or app.status not in ("approved", "verified", "under_review"):
        raise PermissionDenied
    if not reason or len(reason) > 1000:
        raise ValidationError("ফেরত দেওয়ার কারণ লিখুন।")
    place = lock_place(app.school, plan.class_section_id)
    Quota.objects.select_for_update().get(session=app.session, class_section=place)
    now = timezone.now()
    for hold in Hold.objects.select_for_update().filter(application=app, status="held"):
        hold.status = "released" if hold.expires_at > now else "expired"
        hold.released_at = now
        hold.save()
    Decision.objects.create(school=app.school, application=app, decision="returned",
        decided_by=request.user, remarks=reason, reviewed_revision=app.revision, operation_reference=operation)
    app.status = "returned"
    app.save()
    trace(request, "M10:review_admission_eligibility", app, ["status"], "AdmissionStatusChanged")
    return app


def replan(request, app, prior, roll):
    require(request, *REPLAN)
    if app.status not in ("draft","submitted","returned") or request.user.pk != prior.reviewed_by_id:
        raise PermissionDenied
    place = lock_place(app.school, prior.class_section_id)
    courses(place, prior.optional_class_subject)
    app.revision += 1
    if app.status != "draft":
        app.status = "submitted"
    app.save()
    create_plan(app,request.user,place,prior.optional_class_subject,roll)
    trace(request, "M10:edit_unconverted_application", app, ["revision","status"], "AdmissionStatusChanged")
    return app


@transaction.atomic
def transition(request, pk, action, revision, fingerprint, reason, operation, roll=None):
    policy()
    if action not in CHANGES and action not in ("return","replan"):
        raise PermissionDenied
    before, after, required = CHANGES.get(action, (None,None,RETURN if action == "return" else REPLAN))
    require(request, *DETAIL, *required, critical=action in ("approve","reject","convert"))
    app = Application.objects.select_for_update().get(school=request.school, pk=pk)
    if app.source == "ONLINE":
        require(request,ONLINE_READ,ONLINE_REVIEW)
    elif app.source != "MANUAL":
        raise PermissionDenied
    plan = app.plans.get(reviewed_revision=app.revision)
    data = snapshot(app, plan)
    if str(app.revision) != revision or fingerprint != plan.fingerprint or bound_digest(app, plan, data) != fingerprint:
        raise ValidationError("আবেদন পরিবর্তিত হয়েছে। আবার যাচাই করুন।")
    if action == "convert" and app.status == "confirmed":
        require(request, "M10:retry_conversion")
        if app.confirmation.request_fingerprint == fingerprint and not app.confirmation.reversed_at:
            return app
    if app.session.status not in ("open","closed"):
        raise ValidationError("সেশন সমাপ্ত হয়েছে।")
    if action == "return":
        return return_plan(request, app, plan, reason, operation)
    if action == "replan":
        return replan(request, app, plan, roll)
    if app.status != before:
        raise ValidationError("এই অবস্থায় কাজটি করা যাবে না।")
    if action in ("review","verify","approve","reject") and plan.reviewed_by_id == request.user.pk:
        raise PermissionDenied
    if action != "reject" and plan.effective_from != timezone.localdate():
        raise ValidationError("ভর্তির তারিখ বদলেছে। নতুন বিন্যাস যাচাই প্রয়োজন।")
    common = dict(school=app.school, application=app, reviewed_revision=app.revision)
    if action in ("verify","approve","reject") and not (reason and len(reason) <= 1000):
        raise ValidationError("সিদ্ধান্তের কারণ লিখুন (সর্বোচ্চ ১০০০ অক্ষর)।")
    if action == "submit":
        if not accepting(app.session):
            raise ValidationError("আবেদনের সময় শেষ।")
        app.submitted_at = timezone.now()
    elif action == "verify":
        verify_identity(app, data)
        for kind in ("completeness","eligibility","identity","documents"):
            AdmissionReview.objects.create(**common, review_type=kind, decision="verified",
                input_fingerprint=fingerprint, reviewed_by=request.user, reason=reason)
    elif action in ("approve","reject","convert"):
        reviewed = app.reviews.filter(reviewed_revision=app.revision, input_fingerprint=fingerprint,
            decision="verified").exclude(reviewed_by=plan.reviewed_by).values_list("review_type", flat=True)
        if set(reviewed) != {"completeness","eligibility","identity","documents"}:
            raise ValidationError("যাচাই অসম্পূর্ণ।")
        if action == "approve":
            approve(request, app, plan, data)
        if action == "convert":
            convert(request, app, plan, data)
        else:
            Decision.objects.create(**common, decided_by=request.user, remarks=reason, decision=after,
                                    operation_reference=operation)
    app.status = after
    app.save()
    verb = {"submit":"create_manual_application", "review":"review_application_completeness",
            "verify":"review_admission_eligibility", "approve":"approve_application",
            "reject":"reject_application", "convert":"confirm_conversion"}[action]
    trace(request, "M10:"+verb, app, ["status"], "AdmissionConfirmed" if action=="convert" else "AdmissionStatusChanged")
    return app
