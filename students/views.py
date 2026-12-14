from django.conf import settings
from django.contrib import messages
from django.core.exceptions import PermissionDenied, ValidationError
from django.core.paginator import Paginator
from django.db import IntegrityError
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_http_methods

from accounts.access import operator, require
from schools.navigation import menu
from .forms import Registration
from .models import Student
from .services import REGISTER, register


@operator
@require_http_methods(["GET", "POST"])
def directory(request, pk=None):
    require(request, "M06:view_search_students")
    ctx = dict(menu=menu(request), title="শিক্ষার্থী", grants=request.grants)
    students = Student.objects.filter(school=request.school)
    if pk:
        require(request, "M06:view_student_profile")
        item = get_object_or_404(students, pk=pk)
        ctx["item"] = item
        if "M06:view_authorized_guardian_details" in request.grants:
            ctx["contacts"] = item.contacts.filter(unlinked_at=None).select_related("guardian")
        today = timezone.localdate()
        if "M06:view_current_enrollment" in request.grants:
            placements = item.enrollments.filter(Q(effective_to=None) | Q(effective_to__gt=today),
                                                  effective_from__lte=today, status="active")
            for entry in placements:
                if "M06:view_enrolled_subjects" in request.grants:
                    entry.current = entry.subjects.filter(Q(effective_to=None) | Q(effective_to__gt=today),
                                                         effective_from__lte=today, voided_at=None)
            ctx["placements"] = placements
    else:
        if REGISTER <= request.grants and getattr(settings, "DIRECT_STUDENT_REGISTRATION", False):
            form = ctx["form"] = Registration(request)
            if request.method == "POST" and form.is_valid():
                try:
                    receipt = register(request, form.cleaned_data)
                except ValidationError as exc:
                    form.add_error(None, " ".join(exc.messages))
                except IntegrityError:
                    form.add_error(None, "তথ্য মিলছে না। নিবন্ধন হয়নি।")
                else:
                    messages.success(request, "নিবন্ধিত শিক্ষার্থী · " + receipt.student.student_code)
                    return redirect("students")
        elif request.method == "POST":
            raise PermissionDenied
        q = ctx["query"] = request.GET.get("q", "").strip()[:100]
        if q:
            students = students.filter(Q(name_bn__icontains=q) | Q(name_en__icontains=q) | Q(student_code__icontains=q))
        ctx["items"] = Paginator(students.order_by("-created_at", "id"), 25).get_page(request.GET.get("p"))
    return render(request, "students/directory.html", ctx)
