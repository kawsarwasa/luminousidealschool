"""Common school-scoped, explicitly allowlisted back-office operations."""
from django import forms
from django.core.exceptions import PermissionDenied, ValidationError
from django.db import models

from accounts.models import CriticalEvent
from schools.models import AcademicYear, Medium, OutboxEvent


def trace(request, action, obj, fields, event=None):
    if obj.school_id != request.school.pk:
        raise PermissionDenied
    module, verb = action.split(":")
    CriticalEvent.objects.create(school=request.school, actor=request.user, module_code=module,
        action=verb, object_type=obj._meta.db_table, object_id=obj.pk, change_summary={"fields": list(fields)})
    if event:
        OutboxEvent.objects.create(school=request.school, actor=request.user, source_module=module, event_type=event,
            entity_type=obj._meta.db_table, entity_id=obj.pk, changed_fields=list(fields))


def form_for(request, model, fields, instance=None, filters=None, bind=True, **kw):
    widgets = {}
    for key in fields:
        field = model._meta.get_field(key)
        if isinstance(field, models.TimeField):
            widgets[key] = forms.TimeInput(format="%H:%M", attrs={"type": "time"})
        elif isinstance(field, models.DateField):
            widgets[key] = forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"})
        elif isinstance(field, models.TextField):
            widgets[key] = forms.Textarea(attrs={"rows": 2})
    cls = forms.modelform_factory(model, fields=fields, widgets=widgets, **kw)
    form = cls(request.POST if bind and request.method == "POST" else None, instance=instance or model(school=request.school))
    for key, field in form.fields.items():
        if isinstance(field, forms.ModelChoiceField):
            target = field.queryset.model
            qs = field.queryset.filter(school=request.school)
            if target == AcademicYear:
                qs = qs.filter(status__in=["draft", "active"]).order_by("-start_date")
            if target == Medium:
                qs = qs.filter(is_enabled=True)
            if hasattr(target, "is_active"):
                qs = qs.filter(is_active=True)
            field.queryset = qs.filter(**(filters or {}).get(key, {}))
    return form


def check_revision(request, obj):
    if request.POST.get("revision") != obj.updated_at.isoformat():
        raise ValidationError("তথ্য বদলেছে। পেজটি আবার খুলুন।")
