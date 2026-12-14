from django.db import models
from django.db.models import Q

from core.models import TimestampedModel
from .validators import established_year, nonblank


class EducationBoard(TimestampedModel):
    code = models.CharField(max_length=20, unique=True, validators=[nonblank])
    name_bn = models.CharField(max_length=160, validators=[nonblank])
    name_en = models.CharField(max_length=160, null=True, blank=True)

    class Meta:
        db_table = "education_boards"
        ordering = ("code",)

    def __str__(self):
        return self.name_bn

class School(TimestampedModel):
    name_bn = models.CharField(max_length=200, validators=[nonblank])
    name_en = models.CharField(max_length=200, null=True, blank=True)
    eiin = models.CharField(max_length=20, null=True, blank=True)
    board = models.ForeignKey(EducationBoard, blank=True, null=True, on_delete=models.PROTECT)
    address = models.TextField(validators=[nonblank])
    phone = models.CharField(max_length=32, null=True, blank=True)
    email = models.EmailField(max_length=254, null=True, blank=True)
    established_year = models.PositiveSmallIntegerField(null=True, blank=True, validators=[established_year])

    class Meta:
        db_table = "schools"
        constraints = [
            models.UniqueConstraint(fields=["eiin"], condition=Q(eiin__isnull=False),
                                    name="schools_eiin_unique"),
            models.CheckConstraint(condition=~Q(eiin=""), name="schools_eiin_nonempty"),
            models.CheckConstraint(condition=Q(established_year__isnull=True) | Q(established_year__gt=0),
                                   name="schools_year_positive"),
        ]

    def __str__(self):
        return self.name_bn


from .changes import ChangeAction, ChangeRequest, ConfigurationVersion, EventDelivery, OutboxEvent
from .config_models import AcademicYear, DocumentTemplate, Holiday, Medium, SchoolSettings, TemplateFamily, WorkingDay
from .config_models import PeriodSetting
