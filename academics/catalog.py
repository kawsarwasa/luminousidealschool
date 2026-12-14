from dataclasses import dataclass
from django.conf import settings
from django.core.exceptions import PermissionDenied, ValidationError
from django.utils import timezone

from accounts.access import require
from core.office import trace, check_revision
from schools import workflow
from schools.models import PeriodSetting
from .models import AcademicGroup, Classroom, ClassSection, ClassSubject, SchoolClass, Section, Shift, Subject


@dataclass(frozen=True)
class Resource:
    title: str
    model: type
    fields: tuple
    create: str
    update: str = ""
    editable: tuple = ()


RESOURCES = {
    "classes": Resource("শ্রেণি", SchoolClass, ("name_bn", "name_en", "class_code", "level_order"),
                        "create_class_identity", "edit_class_descriptive_metadata", ("name_bn", "name_en")),
    "sections": Resource("শাখা", Section, ("name",), "maintain_section_master", "maintain_section_master", ("name",)),
    "shifts": Resource("শিফট", Shift, ("name", "start_time", "end_time"), "maintain_shift_master",
                       "maintain_shift_master", ("name",)),
    "groups": Resource("বিভাগ", AcademicGroup, ("name", "code"), "maintain_academic_group_master",
                       "maintain_academic_group_master", ("name",)),
    "subjects": Resource("বিষয়", Subject, ("subject_code", "name_bn", "name_en", "short_name"),
                         "create_subject_master", "edit_subject_metadata", ("name_bn", "name_en", "short_name")),
    "rooms": Resource("শ্রেণিকক্ষ", Classroom, ("room_code", "room_name", "capacity", "room_type"),
                      "create_classroom", "edit_room_details_capacity", ("room_name", "room_type", "capacity")),
    "placements": Resource("শ্রেণি ও আসন", ClassSection,
        ("academic_year", "grade", "medium", "group", "section", "shift", "capacity"),
        "create_yearly_class_section_combination", "set_physical_capacity", ("capacity",)),
    "teaching": Resource("শ্রেণিভিত্তিক বিষয়", ClassSubject,
        ("academic_year", "grade", "medium", "group", "subject", "subject_type", "weekly_periods"),
        "create_class_subject_combination", "set_weekly_period_requirement", ("weekly_periods",)),
    "periods": Resource("ক্লাস ও বিরতি", PeriodSetting,
        ("academic_year", "shift", "period_count", "duration_minutes", "start_time", "break_after", "break_duration"),
        "configure_period_defaults"),
}


def grant(resource, editing=False):
    prefix = "M04:" if resource.model is PeriodSetting else "M12:"
    return prefix + (resource.update if editing else resource.create)


def validate_dimensions(obj):
    if isinstance(obj, ClassSection):
        rules = getattr(settings, "ACADEMIC_DIMENSIONS", {}).get(str(obj.grade_id), {})
        for dimension in ("section", "shift"):
            if not getattr(obj, dimension + "_id") and rules.get(dimension) != "absent":
                raise ValidationError("শাখা ও শিফট নির্বাচন করুন। বাদ দিতে হলে প্রতিষ্ঠানের অনুমোদিত নিয়ম প্রয়োজন।")
            if getattr(obj, dimension + "_id") and rules.get(dimension) == "absent":
                raise ValidationError("শ্রেণির অনুমোদিত কাঠামো মিলছে না।")
    if isinstance(obj, ClassSubject):
        others = ClassSubject.objects.filter(school=obj.school, academic_year=obj.academic_year,
            grade=obj.grade, medium=obj.medium, subject=obj.subject, status="active").exclude(pk=obj.pk)
        if (others.filter(group=None) if obj.group_id else others.exclude(group=None)).exists():
            raise ValidationError("বিভাগসহ ও বিভাগ ছাড়া একই বিষয় একসঙ্গে রাখা যাবে না।")


def save(request, resource, form, editing, original_capacity):
    obj = form.instance
    permission = grant(resource, editing)
    require(request, permission)
    if editing:
        check_revision(request, obj)
        if getattr(obj, "status", "active") != "active" or not getattr(obj, "is_active", True):
            raise PermissionDenied
        if original_capacity is not None and obj.capacity < original_capacity:
            raise ValidationError("আসন কমানোর আগে ভর্তি, সংরক্ষিত আসন ও প্রকাশিত সময়সূচি যাচাই প্রয়োজন।")
    if isinstance(obj, (ClassSection, ClassSubject)):
        require(request, "M12:resolve_academic_year_context")
        validate_dimensions(obj)
        if isinstance(obj, ClassSection):
            require(request, "M12:set_physical_capacity")
        else:
            if not editing:
                require(request, "M12:set_compulsory_optional_type")
            if obj.weekly_periods is not None or editing:
                require(request, "M12:set_weekly_period_requirement")
            if editing:
                obj.revision += 1
    if isinstance(obj, PeriodSetting):
        workflow.check_base(request)
        if obj.academic_year.status != "draft":
            raise ValidationError("প্রাথমিক ক্লাস বিন্যাসের জন্য খসড়া বর্ষ নির্বাচন করুন।")
        if obj.break_after is not None:
            require(request, "M04:configure_break_defaults")
        obj.full_clean()
        obj.save()
        workflow.record(request, obj, {f: getattr(obj, obj._meta.get_field(f).attname)
                                      for f in resource.fields}, "PeriodDefaultsChanged")
        return
    obj.full_clean()
    obj.save()
    trace(request, permission, obj, form.changed_data, "AcademicStructureChanged")
