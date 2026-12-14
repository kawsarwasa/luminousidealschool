from django.shortcuts import render
from django.views.decorators.http import require_GET

from accounts.access import operator


def menu(request):
    return []


@require_GET
@operator
def office(request):
    return render(request, "backoffice/office.html", {"menu": menu(request)})
