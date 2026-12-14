import re

from django.core.exceptions import ValidationError
from django.db import transaction


def digits(value):
    return value.strip().translate(str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789")) if value else None


def phone(value):
    if not re.fullmatch(r"\+?[0-9]+", re.sub(r"[ ().-]", "", digits(value) or "")):
        raise ValidationError("ফোন নম্বর যাচাই করুন।")


def next_code(model, school, prefix):
    if not transaction.get_connection().in_atomic_block:
        raise RuntimeError("Code allocation requires a transaction")
    sequence, _ = model.objects.select_for_update().get_or_create(school=school)
    sequence.last_allocated += 1
    sequence.save(update_fields=["last_allocated", "updated_at"])
    return f"{prefix}-{int(sequence.last_allocated):06d}"
