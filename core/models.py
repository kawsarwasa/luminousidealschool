import uuid
from django.db import models

class TimestampedModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class SchoolScopedModel(TimestampedModel):
    school = models.ForeignKey("schools.School", on_delete=models.PROTECT)

    class Meta:
        abstract = True
