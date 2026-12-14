from django import forms
from django.contrib import messages
from django.core.exceptions import PermissionDenied, ValidationError
from django.core.paginator import Paginator
from django.db import IntegrityError, transaction
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from accounts.access import operator, require
from core.identity import next_code
from core.office import form_for, trace
from hr.models import Appointment, Department, Designation, EmploymentType, Entitlement, Leave, LeaveType
from hr.services import count_dates, decide_leave, remaining
from schools.models import Medium
from schools.navigation import menu
from .models import Availability, Qualification, Workload, Assignment, Employee, Expertise, Staff, StaffSequence, Teacher, TeacherMedium


IDENTITY = ("name_bn","name_en","joining_date","designation","employment_type","phone","email","address","dob","nid")
# Resource name, model, read permission, write permission, explicitly editable attributes.
QUALIFICATIONS = ("staff","degree","institution","subject","passing_year","result")
SCHEDULE = ("teacher","academic_year","effective_from","effective_to")
PAGES = {
    "departments": ("বিভাগ", Department, "M09:manage_departments", "M09:manage_departments", ("name","description")),
    "employment": ("নিয়োগের ধরন", EmploymentType, "M09:manage_employment_types", "M09:manage_employment_types", ("name","description")),
    "designations": ("পদবি", Designation, "M09:manage_designations", "M09:manage_designations", ("name","staff_type","department","rank")),
    "teachers": ("শিক্ষক", Staff, "M07:view_search_teachers", "M07:register_teacher", IDENTITY),
    "employees": ("কর্মচারী", Staff, "M08:view_search_employees", "M08:register_employee", IDENTITY),
    "subjects": ("দক্ষতা", Expertise, "M07:view_teacher_expertise", "M07:assign_subject_expertise", ("teacher","subject")),
    "assignments": ("পাঠদানের দায়িত্ব", Assignment, "M07:view_assigned_classes_subjects", "M07:assign_teacher_to_class_subject",
                    ("teacher","class_section","class_subject","effective_from","effective_to")),
    "teacher-education": ("শিক্ষকের শিক্ষা", Qualification, "M07:manage_educational_qualifications",
                          "M07:add_educational_qualification", QUALIFICATIONS),
    "employee-education": ("কর্মচারীর শিক্ষা", Qualification, "M08:manage_qualifications",
                           "M08:add_qualification", QUALIFICATIONS),
    "availability": ("শিক্ষকের সময়", Availability, "M07:manage_availability_schedule",
                     "M07:configure_teacher_availability", SCHEDULE+("weekday","start_time","end_time","availability_type")),
    "limits": ("পিরিয়ড সীমা", Workload, "M07:view_teacher_workload",
               "M07:configure_teacher_workload_limits", SCHEDULE+("max_daily_periods","max_weekly_periods")),
    "appointments": ("নিয়োগ", Appointment, "M09:view_staff_appointments", "", ("staff","designation","employment_type","effective_from")),
    "types": ("ছুটির ধরন", LeaveType, "M09:manage_leave_types", "M09:manage_leave_types", ("name","applicable_staff_type","day_count_policy")),
    "allowance": ("প্রাপ্য ছুটি", Entitlement, "M09:view_leave_entitlements", "M09:set_leave_entitlement",
                  ("staff","academic_year","leave_type","entitled_days")),
    "leave": ("ছুটির আবেদন", Leave, "M09:view_leave_applications", "M09:create_leave_application",
              ("entitlement","start_date","end_date","reason")),
}


def save_person(request, form, person, grant):
    require(request, "M09:create_initial_appointment")
    possible = Staff.objects.filter(school=request.school).filter(
        Q(phone=person.phone) | Q(name_bn__iexact=person.name_bn, name_en__iexact=person.name_en))
    if possible.exists():
        raise ValidationError("একই ধরনের তথ্য পাওয়া গেছে। নিবন্ধনের আগে পরিচয় পর্যালোচনা প্রয়োজন।")
    person.staff_code = next_code(StaffSequence, request.school, "STF")
    person.full_clean()
    person.save()
    if person.staff_type == "teacher":
        teacher = Teacher.objects.create(school=request.school, staff=person)
        for medium in form.cleaned_data["mediums"]:
            TeacherMedium.objects.create(school=request.school, teacher=teacher, medium=medium)
    else:
        Employee.objects.create(school=request.school, staff=person, department=person.designation.department)
    appointment = Appointment.objects.create(school=request.school, staff=person, designation=person.designation,
        employment_type=person.employment_type, department=person.designation.department, effective_from=person.joining_date)
    trace(request, grant, person, form.changed_data, "StaffEligibilityChanged")
    trace(request, "M09:create_initial_appointment", appointment, ["effective_from"], "StaffAppointmentChanged")


def save_record(request, form, grant):
    obj = form.save(commit=False)
    if isinstance(obj, Staff):
        return save_person(request, form, obj, grant)
    if isinstance(obj, Leave):
        obj.staff, obj.leave_type = obj.entitlement.staff, obj.entitlement.leave_type
        count_dates(obj)
    obj.full_clean()
    obj.save()
    event = {Availability: "TeacherAvailabilityChanged", Workload: "TeacherWorkloadPolicyChanged",
             Assignment: "TeacherAssignmentChanged", Entitlement: "LeaveEntitlementChanged"}.get(type(obj))
    trace(request, grant, obj, form.changed_data, event)


@operator
@require_http_methods(["GET","POST"])
def people(request, page):
    if page not in PAGES:
        raise PermissionDenied
    title, model, read, write, fields = PAGES[page]
    require(request, read)
    school = request.school
    tabs = [(key, p[0]) for key,p in PAGES.items() if p[2] in request.grants]
    rows = model.objects.filter(school=school)
    form, error, instance = None, None, None
    filters = {}
    display = fields
    query = request.GET.get("q","").strip()[:100]
    if model is Staff:
        kind = "teacher" if page == "teachers" else "employee"
        instance = Staff(school=school, staff_type=kind)
        filters["designation"] = {"staff_type": kind}
        rows = rows.filter(staff_type=kind).select_related("designation")
        if query:
            rows = rows.filter(Q(staff_code__icontains=query) | Q(name_bn__icontains=query) | Q(name_en__icontains=query))
        display = ("staff_code", "name_bn", "name_en", "designation")
    if model == Qualification:
        kind = page.split("-")[0]
        filters["staff"] = {"staff_type": kind}
        rows = rows.filter(staff__staff_type=kind, archived_at=None).select_related("staff")
    if model == Leave:
        display = ("staff", "leave_type", "start_date", "end_date", "status", "counted_days")
        rows = rows.select_related("staff", "leave_type")
    if model == Assignment:
        filters.update(class_section={"status":"active"}, class_subject={"status":"active"})
    if write in request.grants and (model is not Staff or "M09:create_initial_appointment" in request.grants):
        form = form_for(request, model, fields, instance=instance, filters=filters)
        if page == "teachers":
            form.fields["mediums"] = forms.ModelMultipleChoiceField(
                Medium.objects.filter(school=school, is_enabled=True), label="পাঠদানের মাধ্যম", widget=forms.CheckboxSelectMultiple)
    if request.method == "POST":
        try:
            with transaction.atomic():
                if page == "leave" and request.POST.get("decision"):
                    leave = get_object_or_404(rows.select_for_update(of=("self",)), pk=request.POST.get("target"))
                    decide_leave(request, leave, request.POST["decision"])
                else:
                    if form is None:
                        raise PermissionDenied
                    if not form.is_valid():
                        raise ValidationError("ফর্মের চিহ্নিত তথ্য যাচাই করুন।")
                    save_record(request, form, write)
            messages.success(request, "তথ্য সংরক্ষিত হয়েছে।")
            return redirect("people", page=page)
        except ValidationError as exc:
            error = " ".join(exc.messages)
        except IntegrityError:
            error = "নাম বা পরিচিতি আগে থেকেই আছে। তথ্য যাচাই করুন।"
    labels = {"staff_code":"কর্মী কোড", "status":"অবস্থা", "counted_days":"অনুমোদিত দিন", "effective_from":"শুরু"}
    headers = [labels.get(f, model._meta.get_field(f).verbose_name) for f in display]
    balance = page == "allowance" and "M09:view_leave_balance" in request.grants
    if balance:
        headers.append("অবশিষ্ট")
    items = Paginator(rows.order_by("-created_at","id"), 25).get_page(request.GET.get("p"))
    for row in items:
        row.cells = [getattr(row, f"get_{f}_display")() if model._meta.get_field(f).choices
                     else getattr(row, f) for f in display]
        if balance:
            row.cells.append(remaining(row))
    return render(request, "staff/people.html", dict(title=title, menu=menu(request), page=page, tabs=tabs, form=form,
                  error=error, items=items, headers=headers, grants=request.grants, query=query))
