"""Session-level admission statistics. Never persist a report or materialize applicant identities."""
import csv
from hashlib import sha256
import json

from django import forms
from django.core import signing
from django.core.exceptions import PermissionDenied
from django.db.models import Count, Q
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_http_methods

from academics.models import SchoolClass
from accounts.access import operator, require
from core.office import trace
from schools.navigation import menu
from .models import Application, Session
from .services import ONLINE_READ

STATUS = {"returned":"ফেরত দেওয়া হয়েছে", "draft":"খসড়া", "open":"চলমান", "closed":"বন্ধ", "finalized":"সমাপ্ত", "submitted":"জমা হয়েছে",
          "under_review":"যাচাই চলছে", "verified":"যাচাই সম্পন্ন", "approved":"অনুমোদিত", "rejected":"প্রত্যাখ্যাত",
          "confirmed":"ভর্তি সম্পন্ন"}

MANUAL = "M10:generate_admission_report"
ONLINE = "M11:generate_online_admission_status_report"
DOWNLOAD = {
    "MANUAL": ("M10:download_admission_report",),
    "ONLINE": ("M11:export_online_report", "M11:download_online_report"),
}
HEADINGS = ("আবেদনের শ্রেণি", "অবস্থা", "আবেদন", "ভর্তি সম্পন্ন")
SIGNER = "admissions.status.summary.v1"


def choices(grants):
    options = []
    if MANUAL in grants:
        options.append(("MANUAL", "অফিস"))
    if {ONLINE, ONLINE_READ} <= grants:
        options.append(("ONLINE", "অনলাইন"))
    return options


class Filters(forms.Form):
    source = forms.ChoiceField(label="আবেদনের উৎস")
    grade = forms.ModelChoiceField(label="শ্রেণি", queryset=SchoolClass.objects.none(), required=False,
                                   empty_label="সব শ্রেণি")
    status = forms.ChoiceField(label="অবস্থা", required=False)
    start = forms.DateField(label="জমার তারিখ থেকে", required=False, widget=forms.DateInput(attrs={"type":"date"}))
    end = forms.DateField(label="জমার তারিখ পর্যন্ত", required=False, widget=forms.DateInput(attrs={"type":"date"}))

    def __init__(self, request, session):
        super().__init__(request.POST if request.method == "POST" else None)
        self.fields["source"].choices = choices(request.grants)
        self.fields["grade"].queryset = SchoolClass.objects.filter(
            school=request.school, pk__in=session.quotas.values("class_section__grade_id")).order_by("level_order")
        self.fields["status"].choices = [("", "সব অবস্থা")] + [
            (key, value) for key, value in STATUS.items() if key not in ("open", "closed", "finalized")]

    def clean(self):
        fields = super().clean()
        if fields.get("start") and fields.get("end") and fields["start"] > fields["end"]:
            raise forms.ValidationError("শুরুর তারিখ শেষের তারিখের পরে হতে পারে না।")
        return fields


def summarize(session, filters):
    apps = Application.objects.filter(school_id=session.school_id, session=session, source=filters["source"],
                                      applied_class__school_id=session.school_id)
    for field, lookup in (("grade", "applied_class"), ("status", "status"),
                          ("start", "submitted_at__date__gte"), ("end", "submitted_at__date__lte")):
        if filters[field]:
            apps = apps.filter(**{lookup: filters[field]})
    confirmed = Q(status="confirmed", confirmation__school_id=session.school_id,
                  confirmation__reversed_at=None)
    groups = apps.values("applied_class_id", "applied_class__name_bn", "status").annotate(
        total=Count("pk", distinct=True), enrolled=Count("pk", filter=confirmed, distinct=True)
    ).order_by("applied_class__level_order", "applied_class_id", "status")
    return [(row["applied_class__name_bn"], STATUS.get(row["status"], "অন্যান্য"),
             row["total"], row["enrolled"]) for row in groups]


def fingerprint(request, session, values, rows):
    filters = {k: str(getattr(v, "pk", v)) for k, v in values.items()}
    data = [request.operator_session.pk, request.school.pk, session.pk, str(session), filters, rows]
    return sha256(json.dumps(data, default=str, sort_keys=True).encode()).hexdigest()


def spreadsheet_text(value):
    # A leading formula marker in a configurable class or session name must remain text.
    value = " ".join(str(value).split())
    return "'" + value if value.startswith(("=", "+", "-", "@")) else value


@operator
@require_http_methods(["GET", "POST"])
def report(request, pk):
    require(request, "M10:view_admission_overview")
    if not choices(request.grants):
        raise PermissionDenied
    session = get_object_or_404(Session, pk=pk, school=request.school)
    form = Filters(request, session)
    ctx = dict(title="ভর্তি প্রতিবেদন", menu=menu(request), form=form, session=session, headings=HEADINGS)
    if request.method == "POST":
        action = request.POST.get("action")
        if action not in ("preview", "download"):
            raise PermissionDenied
        if form.is_valid():
            filters = form.cleaned_data
            source = filters["source"]
            grant = MANUAL if source == "MANUAL" else ONLINE
            require(request, grant)
            downloads = DOWNLOAD[source]
            if action == "download":
                require(request, *downloads, critical=True)
            rows = summarize(session, filters)
            digest = fingerprint(request, session, filters, rows)
            if action == "download":
                try:
                    actual = signing.loads(request.POST.get("proof", ""), salt=SIGNER, max_age=300)
                except signing.BadSignature:
                    actual = None
                if actual != digest:
                    return HttpResponse("তথ্য বা ফিল্টার বদলেছে। আবার প্রতিবেদন দেখুন।", status=409)
                response = HttpResponse(content_type="text/csv; charset=utf-8")
                response["Content-Disposition"] = 'attachment; filename="admission-summary.csv"'
                response.write("\ufeff")
                writer = csv.writer(response)
                writer.writerow(("সেশন", "উৎস", "শুরু", "শেষ", *HEADINGS))
                for grade, label, total, enrolled in rows:
                    writer.writerow((spreadsheet_text(session), source, filters["start"], filters["end"],
                                     spreadsheet_text(grade), label, total, enrolled))
                for permission in downloads:
                    trace(request, permission, session, ["source", "status", "totals"])
                return response
            trace(request, grant, session, ["source", "status", "totals"])
            ctx.update(rows=rows, total=sum(row[2] for row in rows), enrolled=sum(row[3] for row in rows))
            if rows and set(downloads) <= request.grants:
                ctx["proof"] = signing.dumps(digest, salt=SIGNER)
    return render(request, "admissions/report.html", ctx)
