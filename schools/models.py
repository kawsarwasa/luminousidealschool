from django.db import models
from core.models import TimestampedModel

class School(TimestampedModel):
    name_bn = models.CharField(max_length=200)
    name_en = models.CharField(max_length=200, null=True, blank=True)
    eiin = models.CharField(max_length=20, null=True, blank=True)
    address = models.TextField()
    phone = models.CharField(max_length=32, null=True, blank=True)
    email = models.EmailField(max_length=254, null=True, blank=True)
    established_year = models.PositiveSmallIntegerField(null=True, blank=True)

    class Meta:
        db_table = "schools"

    def __str__(self):
        return self.name_bn
