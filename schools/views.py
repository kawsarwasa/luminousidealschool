from django.conf import settings
from django.contrib import messages
from django.core.exceptions import PermissionDenied, ValidationError
from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_GET, require_http_methods

from accounts.access import operator, require
from . import workflow as flow
from .calendar import calendar_summary
from .config_forms import HolidayForm, LocalizationForm, MediumForm, ProfileForm, TemplateForm, WeekForm, YearForm
from .models import (AcademicYear, ChangeRequest, DocumentTemplate, Holiday, Medium, School, SchoolSettings,
                     TemplateFamily, WorkingDay)

from .navigation import PAGES, menu


@require_GET
@operator
def office(request):
    return render(request, "backoffice/office.html", {"menu": menu(request), "demo": getattr(settings, "DEMO_MODE", False)})


def save_calendar(request, year, action, form):
    if year.status != "draft":
        raise ValidationError("প্রকাশিত রুটিন ও পরীক্ষার নির্ভরতা যাচাই না হওয়া পর্যন্ত শুধু খসড়া বর্ষে পরিবর্তন করা যাবে।")
    if action == "week":
        require(request, "M04:configure_weekly_working_days")
        for day in range(7):
            WorkingDay.objects.update_or_create(school=request.school, academic_year=year, weekday=day,
                                                defaults={"is_working": day in form.cleaned_data["days"]})
        flow.record(request, year, form.cleaned_data, "WorkingDaysChanged")
    elif action == "holiday":
        require(request, "M04:add_holiday")
        conflict = Holiday.objects.filter(school=year.school, academic_year=year, status="active",
            start_date__lte=form.instance.end_date, end_date__gte=form.instance.start_date).exists()
        if conflict:
            messages.warning(request, "ছুটির তারিখ অন্য ছুটির সঙ্গে মিলেছে। একদিন একবারই গণনা হবে।")
        holiday = form.save()
        flow.record(request, holiday, form.cleaned_data, "HolidayConfigurationChanged")
    elif action == "cancel":
        require(request, "M04:remove_cancel_holiday")
        holiday = get_object_or_404(Holiday.objects.select_for_update(), school=request.school, academic_year=year,
                                    pk=request.POST.get("holiday_id"), status="active")
        holiday.status = "cancelled"
        holiday.save()
        flow.record(request, holiday, {"status": "cancelled", "title": holiday.title, "start_date": holiday.start_date,
                    "end_date": holiday.end_date, "holiday_type": holiday.holiday_type}, "HolidayConfigurationChanged")
    else:
        raise PermissionDenied


def save_page(request, page, ctx):
    school, action = request.school, request.POST.get("action")
    form = ctx.get("holiday_form" if action == "holiday" else "form")
    flow.check_base(request)
    if page == "calendar" and ("year" not in ctx or action not in ("week", "holiday", "cancel")):
        raise PermissionDenied
    if (page, action) not in (("years", "activate"), ("calendar", "cancel")):
        if form is None or not form.is_valid():
            return False
    if page == "profile":
        require(request, "M04:edit_school_information", "M04:save_configuration_draft")
        flow.draft(request, "profile", school.pk, flow.profile_data(form.instance))
    elif page == "medium":
        flow.draft(request, "medium", school.pk, form.cleaned_data)
    elif page == "years" and action == "activate":
        year = get_object_or_404(AcademicYear, school=school, pk=request.POST.get("year_id"), status="draft")
        flow.draft(request, "year", year.pk, {"name": year.name, "status": "active",
                   "start": year.start_date.isoformat(), "end": year.end_date.isoformat()})
    elif page == "years":
        require(request, "M04:create_academic_year")
        year = form.save()
        flow.audit(request, "create_academic_year", year, status="draft")
        if AcademicYear.objects.filter(school=school, start_date__lte=year.end_date,
                end_date__gte=year.start_date).exclude(pk=year.pk).exists():
            messages.warning(request, "অন্য শিক্ষাবর্ষের সঙ্গে তারিখ মিলেছে। চালু করার আগে যাচাই করুন।")
    elif page == "locale":
        form.save()
        flow.record(request, form.instance, form.cleaned_data, "LocalizationSettingsChanged")
    elif page == "calendar":
        save_calendar(request, ctx["year"], action, form)
    elif page == "templates":
        obj = form.save(commit=False)
        obj.family = TemplateFamily.objects.create(school=school, document_type=obj.document_type)
        obj.version = 1
        obj.save()
        flow.audit(request, "create_template_draft", obj, version=1)
    else:
        raise PermissionDenied
    return True


@require_http_methods(["GET", "POST"])
@operator
def settings_page(request, page):
    if page not in PAGES:
        raise PermissionDenied
    title, detail, grant = PAGES[page]
    require(request, "M04:" + grant)
    school = request.school
    post = request.POST if request.method == "POST" else None
    ctx = dict(title=title, detail=detail, menu=menu(request), page=page, base=flow.version_number(school),
               button="সংরক্ষণ করুন", grants=request.grants)
    prior = {}
    if request.GET.get("revise") and page in ("profile", "medium"):
        require(request, "M04:read_configuration_history")
        try:
            item = get_object_or_404(ChangeRequest, pk=request.GET["revise"], school=school, category=page,
                                     status="returned", submitted_by=request.user)
        except ValidationError:
            raise PermissionDenied from None
        prior = item.proposed_changes
        ctx["revise"] = item
    if page == "profile":
        # ModelForm validation mutates its instance. Isolate it from the authenticated context.
        form = ProfileForm(post, instance=School.objects.get(pk=school.pk), initial=prior, **flow.profile_options())
        ctx.update(form=form, button="খসড়া তৈরি করুন")
        if not {"M04:edit_school_information", "M04:save_configuration_draft"} <= request.grants:
            for field in form.fields.values():
                field.disabled = True
            ctx["button"] = None
    elif page == "medium":
        current = SchoolSettings.objects.filter(school=school).first()
        initial = {"enabled": list(Medium.objects.filter(school=school, is_enabled=True).values_list("code", flat=True)),
                   "default": current.default_medium.code if current and current.default_medium_id else None}
        ctx.update(form=MediumForm(post, initial=prior or initial), button="খসড়া তৈরি করুন")
    elif page == "years":
        ctx["years"] = AcademicYear.objects.filter(school=school).order_by("-start_date")
        if "M04:create_academic_year" in request.grants:
            ctx.update(form=YearForm(post, instance=AcademicYear(school=school)), button="নতুন খসড়া বর্ষ")
    elif page == "locale":
        obj = SchoolSettings.objects.filter(school=school).first() or SchoolSettings(school=school)
        ctx.update(form=LocalizationForm(post, instance=obj))
    elif page == "templates":
        if getattr(settings, "SCHOOL_DOCUMENT_SIZES", None):
            ctx.update(form=TemplateForm(post, instance=DocumentTemplate(school=school)), button="খসড়া তৈরি করুন")
        else:
            ctx["notice"] = "নথির ধরন ও কাগজের অনুমোদিত তালিকা সেট করা হয়নি।"
        if "M04:preview_document_template" in request.grants:
            ctx["drafts"] = DocumentTemplate.objects.filter(school=school, status="draft").order_by("-created_at")[:25]
    elif page == "calendar":
        years = AcademicYear.objects.filter(school=school).order_by("-start_date")
        ctx["years"] = years
        if request.GET.get("year"):
            try:
                year = get_object_or_404(years, pk=request.GET["year"])
            except ValidationError:
                raise PermissionDenied from None
            ctx.update(year=year, summary=calendar_summary(year, year.start_date, year.end_date),
                       holidays=Holiday.objects.filter(school=school, academic_year=year).order_by("start_date"))
            days = WorkingDay.objects.filter(academic_year=year, school=school, is_working=True)
            if year.status == "draft" and "M04:configure_weekly_working_days" in request.grants:
                ctx.update(form=WeekForm(post if request.POST.get("action") == "week" else None,
                                         initial={"days": list(days.values_list("weekday", flat=True))}),
                           button="কর্মদিবস সংরক্ষণ করুন")
            if year.status == "draft" and "M04:add_holiday" in request.grants:
                if getattr(settings, "SCHOOL_HOLIDAY_TYPES", None):
                    ctx["holiday_form"] = HolidayForm(post if request.POST.get("action") == "holiday" else None,
                                                       instance=Holiday(school=school, academic_year=year))
                else:
                    ctx["notice"] = "অনুমোদিত ছুটির ধরন সেট করা হয়নি।"
    elif page == "changes":
        ctx["changes"] = ChangeRequest.objects.filter(school=school).order_by("-created_at")[:50]
    if post is not None:
        try:
            with transaction.atomic():
                if save_page(request, page, ctx):
                    messages.success(request, "সংরক্ষণ হয়েছে।")
                    if (page in ("profile", "medium") or post.get("action") == "activate") and "M04:read_configuration_history" in request.grants:
                        return redirect("settings_page", page="changes")
                    return redirect(request.get_full_path())
        except ValidationError as exc:
            ctx["error"] = " ".join(exc.messages)
        except IntegrityError:
            ctx["error"] = "তথ্যটি আগে থেকেই আছে অথবা অন্য রেকর্ডের সঙ্গে মিলছে না।"
    return render(request, "backoffice/settings.html", ctx)


@require_http_methods(["GET", "POST"])
@operator
def change_detail(request, pk):
    require(request, "M04:read_configuration_history")
    change = get_object_or_404(ChangeRequest.objects.select_for_update(), pk=pk, school=request.school)
    if change.category not in flow.CHANGES:
        raise PermissionDenied
    require(request, {"profile": "M04:view_school_profile", "year": "M04:view_academic_years",
                      "medium": "M04:manage_academic_mediums"}[change.category])
    error = None
    if request.method == "POST":
        try:
            with transaction.atomic():
                flow.transition(request, change, request.POST.get("action"))
            messages.success(request, "সিদ্ধান্ত সংরক্ষণ হয়েছে।")
            return redirect("change_detail", pk=pk)
        except (ValidationError, IntegrityError) as exc:
            error = " ".join(exc.messages) if isinstance(exc, ValidationError) else "তথ্য পরিবর্তিত হয়েছে।"
            change.refresh_from_db()
    old = {}
    if change.category == "profile":
        old = flow.profile_data(request.school)
    elif change.category == "year":
        current = AcademicYear.objects.filter(school=request.school, status="active").first()
        if current:
            old = {"name": current.name, "status": current.status, "start": current.start_date, "end": current.end_date}
    else:
        current = SchoolSettings.objects.filter(school=request.school).first()
        old = {"enabled": list(Medium.objects.filter(school=request.school, is_enabled=True).values_list("code", flat=True)),
               "default": current.default_medium.code if current and current.default_medium_id else None}
    labels = dict(ProfileForm.Meta.labels, status="অবস্থা", name="নাম", start="শুরু", end="শেষ",
                  enabled="চালু মাধ্যম", default="প্রধান মাধ্যম")
    rows = [(labels.get(key, key), old.get(key), value) for key, value in change.proposed_changes.items()]
    return render(request, "backoffice/change.html", dict(title="পরিবর্তনের প্রস্তাব", rows=rows, error=error,
                  change=change, menu=menu(request), grants=request.grants, history=change.actions.order_by("action_at")))
