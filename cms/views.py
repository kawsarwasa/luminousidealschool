from django.contrib import messages
from django.core.exceptions import PermissionDenied, ValidationError
from django.core.paginator import Paginator
from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_http_methods

from accounts.access import operator, require
from schools.navigation import menu
from .forms import DraftForm, Timing
from .models import Item, TYPES
from .services import author_action, decide, save_draft


@operator
@require_http_methods(["GET","POST"])
def desk(request, pk=None):
    require(request,"M02:preview_content")
    base = Item.objects.filter(school=request.school).select_related("draft_version")
    item = get_object_or_404(base.select_for_update(of=("self",)),pk=pk) if pk else None
    grants = request.grants
    multilingual = item and item.draft_version.content_snapshot.get("en")
    can_edit = ("M02:save_content_draft" in grants and (not multilingual or "M02:multilingual_content" in grants)
        and (author_action(item.content_type,True) in grants if item else any(author_action(k) in grants for k in TYPES)))
    action = request.POST.get("action")
    draft = DraftForm(grants,item,request.POST if action == "draft" else None) if can_edit else None
    timing = Timing(request.POST if action in ("publish","schedule") else None)
    error = None
    if request.method == "POST":
        try:
            with transaction.atomic():
                if action == "draft":
                    if not draft:
                        raise PermissionDenied
                    if draft.is_valid():
                        saved = save_draft(request,item,draft.cleaned_data)
                        messages.success(request,"খসড়া সংরক্ষিত হয়েছে।")
                        return redirect("cms_item",saved.pk)
                elif not item:
                    raise PermissionDenied
                elif action in ("cancel","unpublish") or timing.is_valid():
                    decide(request,item,action,getattr(timing,"cleaned_data",{}))
                    messages.success(request,"প্রকাশনার অবস্থা হালনাগাদ হয়েছে।")
                    return redirect("cms_item",pk)
        except ValidationError as exc:
            error = " ".join(exc.messages)
        except IntegrityError:
            error = "লিংকটি ব্যবহৃত হচ্ছে অথবা তথ্য বদলেছে। অন্য লিংক দিয়ে চেষ্টা করুন।"
    ctx = dict(title="ওয়েবসাইট প্রকাশনা", menu=menu(request), item=item, form=draft, grants=grants,
               timing=timing, error=error)
    if item:
        ctx["pending"] = item.schedules.filter(execution_status="pending").first()
        ctx["can_publish"] = "M02:publish_content" in grants and item.draft_version.created_by_id != request.user.pk
        ctx["history"] = item.versions.order_by("-version_number")[:20]
    else:
        if "M02:search_filter" in grants:
            query = ctx["query"] = request.GET.get("q","").strip()[:100]
            if query:
                base = base.filter(draft_version__content_snapshot__bn__title__icontains=query)
        ctx["rows"] = Paginator(base.order_by("-updated_at","pk"),25).get_page(request.GET.get("p"))
        for row in ctx["rows"]:
            row.expired = row.published_expires_at and row.published_expires_at <= timezone.now()
    return render(request,"cms/desk.html",ctx)
