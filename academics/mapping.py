import hashlib

from django import forms
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.db import transaction, IntegrityError
from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods

from accounts.access import require, operator
from accounts.models import CriticalEvent
from core.office import trace
from schools.models import AcademicYear
from schools.navigation import menu
from schools.workflow import canonical
from .catalog import validate_dimensions
from .models import ClassSection, ClassSubject


class MappingForm(forms.Form):
    source = forms.ModelChoiceField(AcademicYear.objects.none(), label="যে বর্ষ থেকে")
    target = forms.ModelChoiceField(AcademicYear.objects.none(), label="নতুন খসড়া বর্ষ")

    def __init__(self, school, data):
        super().__init__(data)
        years = AcademicYear.objects.filter(school=school).order_by("-start_date")
        self.fields["source"].queryset = years
        self.fields["target"].queryset = years.filter(status="draft")

    def clean(self):
        data = super().clean()
        if data.get("source") and data["source"] == data.get("target"):
            raise ValidationError("দুটি ভিন্ন বর্ষ নির্বাচন করুন।")
        return data


def preview(request, source, target):
    state = [request.school.pk, request.user.pk, source.pk, source.updated_at, target.pk, target.updated_at]
    candidates = []
    for model, keys, extra in (
        (ClassSection, ["grade", "medium", "group", "section", "shift"], ["capacity"]),
        (ClassSubject, ["grade", "medium", "group", "subject"], ["weekly_periods", "subject_type"]),
    ):
        qs = model.objects.filter(school=request.school).order_by("id").select_related(*keys)
        existing = {tuple(getattr(obj, k+"_id") for k in keys): obj for obj in qs.filter(academic_year=target)}
        for item in existing.values():
            state.append([item.pk, item.updated_at])
        for row in qs.filter(academic_year=source, status="active"):
            values = {key: getattr(row, key) for key in keys+extra}
            new = model(school=request.school, academic_year=target, **values)
            conflict = tuple(getattr(row, k+"_id") for k in keys) in existing
            state.append([row.pk, row.updated_at, str(row), [getattr(row, k) for k in extra], conflict])
            if not conflict:
                validate_dimensions(new)
                new.full_clean()
            candidates.append((new, conflict))
    if not candidates:
        raise ValidationError("উৎস বর্ষে কপি করার মতো তথ্য নেই।")
    return candidates, hashlib.sha256(canonical(state).encode()).hexdigest()


@require_http_methods(["GET", "POST"])
@operator
def mapping(request):
    require(request, "M12:preview_annual_mapping", "M12:academic_structure_report",
            "M12:capacity_and_weekly_requirements_report", "M12:resolve_academic_year_context")
    form = MappingForm(request.school, request.POST if request.method == "POST" else None)
    ctx = {"title": "শিক্ষাবর্ষে কাঠামো কপি", "menu": menu(request), "form": form}
    if form.is_valid():
        apply = request.POST.get("operation") == "apply"
        try:
            with transaction.atomic():
                token = request.POST.get("fingerprint", "")
                if apply:
                    require(request, "M12:apply_annual_mapping", critical=True)
                    if CriticalEvent.objects.filter(school=request.school, actor=request.user, module_code="M12",
                            action="apply_annual_mapping", change_summary__fingerprint=token).exists():
                        messages.success(request, "এই কপি আগেই সম্পন্ন হয়েছে।")
                        return redirect("academic", page="placements")
                candidates, fingerprint = preview(request, **form.cleaned_data)
                if apply:
                    if token != fingerprint or request.POST.get("confirm") != "yes":
                        raise ValidationError("প্রস্তাব বদলেছে বা নিশ্চিত করা হয়নি। আবার দেখুন।")
                    count = 0
                    for obj, conflict in candidates:
                        if not conflict:
                            validate_dimensions(obj)
                            obj.full_clean()
                            obj.save()
                            trace(request, "M12:apply_annual_mapping", obj, ["academic_year"], "AcademicStructureChanged")
                            count += 1
                    CriticalEvent.objects.create(school=request.school, actor=request.user, module_code="M12",
                        action="apply_annual_mapping", object_type="academic_years", object_id=form.cleaned_data["target"].pk,
                        change_summary={"fingerprint": fingerprint, "created": count})
                    messages.success(request, f"{count}টি নতুন রেকর্ড তৈরি হয়েছে।")
                    return redirect("academic", page="placements")
                ctx.update(candidates=candidates, fingerprint=fingerprint,
                           allowed="M12:apply_annual_mapping" in request.grants)
        except ValidationError as exc:
            form.add_error(None, " ".join(exc.messages))
        except IntegrityError:
            form.add_error(None, "নতুন কাঠামোর সঙ্গে সংঘর্ষ হয়েছে।")
    return render(request, "academics/mapping.html", ctx)
