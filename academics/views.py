from django.contrib import messages
from django.core.exceptions import PermissionDenied, ValidationError
from django.core.paginator import Paginator
from django.db import IntegrityError, transaction
from django.db.models import Q, CharField
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from accounts.access import operator, require
from core.office import form_for
from schools.navigation import menu
from schools.workflow import version_number
from .catalog import RESOURCES, grant, save


@require_http_methods(["GET", "POST"])
@operator
def catalog(request, page):
    require(request, "M12:academic_structure_report")
    if page not in RESOURCES:
        raise Http404
    resource = RESOURCES[page]
    model = resource.model
    fields = resource.fields
    if page == "periods":
        require(request, "M04:configure_period_defaults")
    if page in ("placements", "teaching"):
        require(request, "M12:capacity_and_weekly_requirements_report")
    rows = model.objects.filter(school=request.school)
    editing = bool(request.GET.get("edit"))
    instance = None
    if editing:
        if not resource.update:
            raise PermissionDenied
        require(request, grant(resource, True))
        try:
            instance = get_object_or_404(rows.select_for_update(), pk=request.GET["edit"])
        except ValidationError:
            raise Http404 from None
    current_capacity = getattr(instance, "capacity", None)
    form = None
    if grant(resource, editing) in request.grants:
        form = form_for(request, model, resource.editable if editing else fields, instance=instance)
    if request.method == "POST":
        if not form:
            raise PermissionDenied
        if form.is_valid():
            try:
                with transaction.atomic():
                    save(request, resource, form, editing, current_capacity)
                messages.success(request, "তথ্য সংরক্ষণ হয়েছে।")
                return redirect("academic", page=page)
            except ValidationError as exc:
                form.add_error(None, " ".join(exc.messages))
            except IntegrityError:
                form.add_error(None, "একই তথ্য আগে থেকেই আছে অথবা নির্বাচিত মান সঠিক নয়।")
    query = request.GET.get("q", "").strip()[:100]
    filter_q = Q()
    for key in fields:
        field = model._meta.get_field(key)
        if isinstance(field, CharField):
            filter_q |= Q(**{key+"__icontains": query})
        if field.many_to_one:
            search_key = "name_bn" if key in ("grade", "subject") else "name"
            filter_q |= Q(**{key+"__"+search_key+"__icontains": query})
    if query:
        rows = rows.filter(filter_q)
    rows = rows.select_related(*(f for f in fields if model._meta.get_field(f).many_to_one))
    if not rows.ordered:
        rows = rows.order_by("-created_at", "id")
    items = Paginator(rows, 25).get_page(request.GET.get("p"))
    for item in items:
        item.cells = [getattr(item, f"get_{key}_display")() if model._meta.get_field(key).choices
                      else getattr(item, key) for key in fields]
    tabs = [(k, r.title) for k, r in RESOURCES.items()
            if (k != "periods" or "M04:configure_period_defaults" in request.grants)
            and (k not in ("placements", "teaching") or "M12:capacity_and_weekly_requirements_report" in request.grants)]
    return render(request, "academics/catalog.html", dict(menu=menu(request), page=page, title=resource.title,
        form=form, editing=instance, items=items, query=query, tabs=tabs, base=version_number(request.school),
        headers=[model._meta.get_field(f).verbose_name for f in fields],
        can_edit=resource.update and grant(resource, True) in request.grants,
        can_map={"M12:preview_annual_mapping", "M12:capacity_and_weekly_requirements_report"} <= request.grants))
