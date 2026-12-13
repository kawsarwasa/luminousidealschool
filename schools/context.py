from uuid import UUID

from django.conf import settings
from django.core.exceptions import PermissionDenied

from .models import School


def deployed_school():
    """The protected application serves the institution identified by deployment settings."""
    try:
        school_id = UUID(str(settings.LUMINOUS_SCHOOL_ID))
    except (TypeError, ValueError):
        raise PermissionDenied from None
    try:
        return School.objects.get(pk=school_id)
    except School.DoesNotExist:
        raise PermissionDenied from None
