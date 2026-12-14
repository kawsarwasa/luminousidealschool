from datetime import timedelta
from uuid import uuid4

from django.core.exceptions import PermissionDenied, ValidationError
from django.db.models import Sum
from django.utils import timezone

from accounts.access import require
from accounts.models import CriticalEvent
from core.office import check_revision, trace
from schools.models import Holiday, WorkingDay
from schools.workflow import latest
from .models import Entitlement, Leave, LeaveDecision


def remaining(allowance):
    used = Leave.objects.filter(entitlement=allowance, status="approved").aggregate(n=Sum("counted_days"))["n"] or 0
    return allowance.entitled_days - used


def count_dates(leave):
    allowance = leave.entitlement
    allowance.full_clean()
    year = allowance.academic_year
    if not year.start_date <= leave.start_date <= leave.end_date <= year.end_date:
        raise ValidationError("ছুটি একই শিক্ষাবর্ষের মধ্যে হতে হবে।")
    if leave.staff.status != "active" or not leave.staff.appointments.filter(
            effective_from__lte=leave.start_date, effective_to=None).exists():
        raise ValidationError("এই সময়ে কার্যকর নিয়োগ পাওয়া যায়নি।")
    dates = [leave.start_date + timedelta(days=i) for i in range((leave.end_date-leave.start_date).days+1)]
    if leave.leave_type.day_count_policy == "working":
        days = dict(WorkingDay.objects.filter(academic_year=year).values_list("weekday","is_working"))
        if len(days) != 7:
            raise ValidationError("কর্মদিবস নির্ধারণ করুন।")
        ranges = list(Holiday.objects.filter(academic_year=year, status="active", start_date__lte=leave.end_date,
            end_date__gte=leave.start_date).values_list("start_date","end_date"))
        dates = [d for d in dates if days[d.weekday()] and not any(a <= d <= b for a,b in ranges)]
    elif leave.leave_type.day_count_policy != "calendar":
        raise ValidationError("ছুটি গণনার নীতি অনুপস্থিত।")
    if not dates:
        raise ValidationError("গণনাযোগ্য দিন নেই।")
    return [d.isoformat() for d in dates]


def decide_leave(request, leave, action):
    if action not in ("approve", "reject"):
        raise PermissionDenied
    grant = "M09:" + action + "_leave"
    require(request, grant, "M09:review_leave_eligibility", critical=True)
    check_revision(request, leave)
    if leave.status != "pending" or CriticalEvent.objects.filter(
        school=request.school, actor=request.user, object_id=leave.pk, action="create_leave_application").exists():
        raise PermissionDenied
    reason = request.POST.get("remarks", "").strip()
    if len(reason)>1000 or (action == "reject" and not reason):
        raise ValidationError("সিদ্ধান্তের কারণ প্রয়োজন।")
    if action == "approve":
        allowance = Entitlement.objects.select_for_update().get(pk=leave.entitlement_id, school=request.school)
        if allowance.staff_id != leave.staff_id or allowance.leave_type_id != leave.leave_type_id:
            raise PermissionDenied
        dates = count_dates(leave)
        if Leave.objects.filter(staff=leave.staff, status="approved", start_date__lte=leave.end_date,
                                end_date__gte=leave.start_date).exists() or remaining(allowance) < len(dates):
            raise ValidationError("অনুমোদিত ছুটির সঙ্গে সময় মিলে যাচ্ছে অথবা প্রাপ্য ছুটি যথেষ্ট নয়।")
        leave.counted_dates, leave.counted_days = dates, len(dates)
        leave.calendar_version_reference = latest(request.school)
        leave.approved_by = request.user
    leave.status = "approved" if action == "approve" else "rejected"
    leave.decided_at, leave.decision_remarks = timezone.now(), reason
    LeaveDecision.objects.create(school=request.school, application=leave, operation_reference=uuid4(), old_status="pending",
        new_status=leave.status, decided_by=request.user, decided_at=leave.decided_at, reason=reason,
        counted_days=leave.counted_days, reviewed_revision=leave.revision)
    leave.revision += 1
    leave.save()
    trace(request, grant, leave, ["status","counted_days"], "LeaveDecisionChanged")
