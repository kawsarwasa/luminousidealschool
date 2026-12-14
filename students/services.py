import json

from django.conf import settings
from django.core.exceptions import PermissionDenied, ValidationError
from django.db import transaction
from django.db.models import Max, Q
from django.utils import timezone
from django.utils.crypto import salted_hmac

from academics.catalog import validate_dimensions
from academics.models import CONTEXT, ClassSection, ClassSubject
from accounts.access import require
from core.identity import next_code, phone
from core.office import trace
from .forms import PROFILE
from .models import Enrollment, Guardian, GuardianLink, Receipt, Roll, Student, StudentSequence, StudentSubject

REGISTER = frozenset("M06:" + verb for verb in (
    "register_student", "create_or_link_guardian", "set_primary_guardian_emergency_contact",
    "assign_academic_context", "create_academic_enrollment", "assign_validate_roll", "assign_compulsory_subjects"))


def digest(data):
    encoded = json.dumps({key: getattr(value, "pk", value) for key, value in data.items()}, sort_keys=True, default=str)
    return salted_hmac("student.enrollment", encoded, algorithm="sha256").hexdigest()


def check_identity(school, data):
    match = Q(date_of_birth=data["date_of_birth"]) & (
        Q(name_bn__iexact=data["name_bn"]) | Q(name_en__iexact=data["name_en"]))
    if data["birth_registration_no"]:
        match |= Q(birth_registration_no=data["birth_registration_no"])
    if Student.objects.filter(match, school=school).exists():
        raise ValidationError("একই পরিচয়ের সম্ভাবনা আছে। আলাদা যাচাই প্রয়োজন।")


def lock_place(school, pk):
    today = timezone.localdate()
    place = ClassSection.objects.select_for_update(of=("self",)).filter(
        pk=pk, school=school, status="active", academic_year__status="active",
        academic_year__start_date__lte=today, academic_year__end_date__gte=today).first()
    if not place:
        raise ValidationError("চলতি শিক্ষাবর্ষ ও সক্রিয় শাখা যাচাই করুন।")
    place.clean()
    validate_dimensions(place)
    return place


def occupancy(place):
    day = timezone.localdate()
    return Enrollment.objects.filter(Q(effective_to=None) | Q(effective_to__gt=day), school=place.school,
        class_section=place, status="active", effective_from__lte=day).count()


def courses(place, optional):
    context = {field+"_id": getattr(place, field+"_id") for field in CONTEXT}
    qs = ClassSubject.objects.filter(**context, status="active")
    subjects = list(qs.filter(subject_type="compulsory"))
    if not subjects:
        raise ValidationError("প্রথমে আবশ্যিক বিষয় নির্ধারণ করুন।")
    if optional:
        selected = qs.filter(pk=optional.pk, subject_type="optional").first()
        if not selected:
            raise ValidationError("ঐচ্ছিক বিষয় মিলছে না।")
        subjects.append(selected)
    for subject in subjects:
        subject.clean()
    return subjects


@transaction.atomic
def register(request, data, application=None):
    from admissions.services import check_seat
    require(request, *REGISTER)
    if application is None and not getattr(settings, "DIRECT_STUDENT_REGISTRATION", False):
        raise PermissionDenied
    if data.get("optional"):
        require(request, "M06:assign_optional_subject")
    if data.get("guardian"):
        require(request, "M06:view_authorized_guardian_details")
    school = request.school
    source = "M10" if application else "M06"
    key = dict(school=school, source_module=source, operation_type="register", operation_reference=data["operation"])
    fingerprint = digest(dict(data, actor=request.user.pk))
    prior = Receipt.objects.filter(**key).first()
    if prior:
        if prior.request_fingerprint != fingerprint:
            raise ValidationError("একই অনুরোধে তথ্য পরিবর্তন করা যাবে না।")
        return prior
    check_identity(school, data)
    place = lock_place(school, data["place"].pk)
    check_seat(place, application)
    subjects = courses(place, data.get("optional"))
    reserved = Roll.objects.filter(school=school, class_section=place)
    roll = data.get("roll") or (reserved.aggregate(last=Max("roll_no"))["last"] or 0) + 1
    if roll > 2147483647 or reserved.filter(roll_no=roll).exists():
        raise ValidationError("রোলটি পাওয়া যাচ্ছে না।")
    student = Student(school=school, student_code=next_code(StudentSequence, school, "ST"),
                      **{k: data[k] for k in PROFILE})
    student.full_clean()
    student.save()
    if data.get("guardian"):
        guardian = Guardian.objects.select_for_update().get(school=school, pk=data["guardian"].pk)
        phone(guardian.phone)
    else:
        guardian = Guardian(school=school, name=data["guardian_name"], phone=data["guardian_phone"])
        guardian.full_clean()
        guardian.save()
    common = dict(school=school, student=student)
    link = GuardianLink.objects.create(**common, guardian=guardian, relationship=data["relationship"],
        is_emergency_contact=bool(data["emergency_phone"]), emergency_phone=data["emergency_phone"])
    reservation = Roll.objects.create(**common, class_section=place, roll_no=roll)
    enrollment = Enrollment.objects.create(**common, class_section=place, academic_year=place.academic_year,
                                            roll_no=roll, effective_from=student.admission_date)
    trace(request, "M06:register_student", student, PROFILE, "StudentProfileCreated")
    trace(request, "M06:create_or_link_guardian", link, ["guardian"], "StudentGuardianRelationshipChanged")
    trace(request, "M06:assign_validate_roll", reservation, ["roll_no"], "StudentRollChanged")
    trace(request, "M06:create_academic_enrollment", enrollment, ["class_section"], "StudentEnrollmentChanged")
    for course in subjects:
        item = StudentSubject.objects.create(school=school, enrollment=enrollment, class_subject=course,
            subject_type=course.subject_type, effective_from=student.admission_date)
        action = "assign_optional_subject" if course.subject_type == "optional" else "assign_compulsory_subjects"
        trace(request, "M06:"+action, item, ["class_subject"], "StudentSubjectAssignmentChanged")
    return Receipt.objects.create(**key, request_fingerprint=fingerprint, student=student,
        enrollment=enrollment, safe_result_summary={"status": "registered"})
