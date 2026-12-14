from uuid import UUID

from django.conf import settings
from django.core.paginator import Paginator
from django.http import Http404
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.utils import translation
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_safe

from admissions.public import config, declaration, open_sessions
from cms.services import project, published, visible
from .home_copy import HOME_COPY, NAVIGATION


def public_id():
    try:
        return UUID(str(settings.LUMINOUS_SCHOOL_ID))
    except ValueError:
        return None


def context(request, language):
    labels = HOME_COPY[language]
    english = language == "en"
    current = "website:" + request.resolver_match.url_name
    alternate = current.removesuffix("_en") if english else current + "_en"
    if current == "website:index_en":
        alternate = "website:home"
    school = public_id()
    preview = getattr(settings, "DEMO_MODE", False) or (settings.DEBUG and not settings.LUMINOUS_SCHOOL_ID)
    suffix = "_en" if english else ""
    enabled = bool(config() and school)
    online = enabled and declaration(school) and open_sessions(school).exists()
    return dict(language=language, labels=labels, preview=preview, tracking=enabled, online=online,
        contact=next(iter(published(school,"contact",language,1)),None),
        navigation=[(anchor, labels[key]) for anchor, key in NAVIGATION],
        home_url=reverse("website:home"+suffix),
        alternate_url=reverse(alternate,kwargs=request.resolver_match.captured_kwargs),
        alternate_language="bn" if english else "en", alternate_label="বাংলা" if english else "English",
        notices_url=reverse("website:notices"+suffix), events_url=reverse("website:events"+suffix))


def respond(request, template, ctx):
    response = render(request, "website/"+template+".html",ctx)
    response.headers["Content-Language"] = ctx["language"]
    return response


def samples(titles, days, months):
    return [dict(title=t,day=d,month=m) for t,d,m in zip(titles,days,months)]


@never_cache
@require_safe
def home(request, language="bn"):
    with translation.override(language):
        ctx = context(request,language)
        labels = ctx["labels"]
        school = public_id()
        for key in ("about","principal","admission"):
            rows = published(school,key,language,1)
            ctx[key] = rows[0] if rows else {}
        for key,kind,count in (("notices","notice",3),("events","event",3),("quotes","testimonial",3),
                               ("questions","faq",6),("facilities","facility",8)):
            ctx[key] = published(school,kind,language,count)
        ctx["questions"] = ctx["questions"] or [dict(title=q,text=a) for q,a in labels["questions"]]
        numbers = ["—"] * 3
        if ctx["preview"]:
            numbers = ["15+", "2,000+", "100+"]
            ctx["quotes"] = ctx["quotes"] or [dict(text=t,title=n) for t,n in labels["quotes"]]
            ctx["facilities"] = ctx["facilities"] or [dict(title=t) for t in labels["facility_names"]]
            ctx["notices"] = ctx["notices"] or samples(labels["notices_example"], [28,24,15],
                ["Jan" if language=="en" else "জানু"]*3)
            ctx["events"] = ctx["events"] or samples(labels["events_example"],["20","05","15"],
                ["Dec","Dec","Nov"] if language=="en" else ["ডিসে","ডিসে","নভে"])
        ctx["highlights"] = list(zip((6,7,8),numbers,[labels[k] for k in ("years","learners","awards")]))
        return respond(request,"home",ctx)


@never_cache
@require_safe
def article(request,slug,language="bn"):
    school = public_id()
    if not school:
        raise Http404
    with translation.override(language):
        row = get_object_or_404(visible(school),slug=slug)
        return respond(request,"article",dict(context(request,language),item=project(row,language)))


@never_cache
@require_safe
def listing(request,kind,language="bn"):
    with translation.override(language):
        school = public_id()
        ctx = context(request,language)
        rows = visible(school).filter(content_type=kind) if school else []
        page = Paginator(rows,15).get_page(request.GET.get("page"))
        ctx.update(page=page,rows=[project(row,language) for row in page],
                   title=ctx["labels"]["all_notices" if kind=="notice" else "all_events"])
        return respond(request,"article",ctx)
