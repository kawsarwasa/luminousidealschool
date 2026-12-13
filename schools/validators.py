from django.core.exceptions import ValidationError
from django.utils import timezone


def established_year(value):
    if not 1 <= value <= timezone.localdate().year:
        raise ValidationError("Enter a year up to the current year.", code="invalid_year")


def nonblank(value):
    if not value.strip():
        raise ValidationError("A nonblank value is required.", code="blank")
