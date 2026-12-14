from datetime import date
from unittest import skipUnless

from django.db import IntegrityError, connection, transaction
from django.test import TestCase

from academics.catalog import RESOURCES, grant
from academics.models import ClassSection, ClassSubject, SchoolClass, Section, Shift, Subject
from accounts.models import GrantScope, Permission, Role, RolePermission, UserRole
from schools.models import AcademicYear, Medium, OutboxEvent, PeriodSetting
from .test_operator import OperatorFixture


class AcademicFixture(OperatorFixture):
    actions = sorted({grant(resource) for resource in RESOURCES.values()} |
                     {grant(resource, True) for resource in RESOURCES.values() if resource.update} |
                     {"M12:"+key for key in ("academic_structure_report", "capacity_and_weekly_requirements_report",
                        "resolve_academic_year_context", "set_compulsory_optional_type", "preview_annual_mapping",
                        "apply_annual_mapping")} | {"M04:configure_break_defaults"})

    def setUp(self):
        super().setUp()
        self.sign_in()
        self.year = AcademicYear.objects.create(school=self.school, name="2026", start_date=date(2026,1,1),
                                                end_date=date(2026,12,31))
        self.medium = Medium.objects.create(school=self.school, code="BN_VERSION", name="বাংলা")
        self.grade = SchoolClass.objects.create(school=self.school, name_bn="ষষ্ঠ", level_order=6)
        self.section = Section.objects.create(school=self.school, name="A")
        self.shift = Shift.objects.create(school=self.school, name="Morning", start_time="08:00", end_time="13:00")
        self.subject = Subject.objects.create(school=self.school, name_bn="গণিত", subject_code="MATH")
        self.context = dict(school=self.school, academic_year=self.year, medium=self.medium, grade=self.grade)
        self.place = ClassSection.objects.create(**self.context, section=self.section, shift=self.shift, capacity=40)
        self.course = ClassSubject.objects.create(**self.context, subject=self.subject, subject_type="compulsory")
        self.fields = {k: v.pk for k, v in self.context.items() if k != "school"}

    def post(self, path, **data):
        return self.client.post("/office/academics/" + path, data)


class AcademicTests(AcademicFixture, TestCase):
    def test_scoped_forms_and_duplicate_detection(self):
        for key in RESOURCES:
            self.assertEqual(self.client.get("/office/academics/"+key+"/").status_code, 200)
        result = self.post("sections/", name="   A   ")
        self.assertEqual(result.status_code, 200)
        self.assertEqual(self.post("sections/", name="B").status_code, 302)
        other = Section.objects.create(school=self.other, name="Other")
        body = dict(**self.fields, shift=self.shift.pk, capacity=30)
        self.assertEqual(self.post("placements/", **body, section=other.pk).status_code, 200)
        self.assertEqual(self.post("placements/", **body).status_code, 200)
        self.assertEqual(self.post("placements/", **body, section=self.section.pk).status_code, 200)
        self.assertEqual(self.post("placements/", **body, section=Section.objects.get(name="B").pk).status_code, 302)
        self.assertEqual(ClassSection.objects.count(), 2)
        self.assertEqual(self.post("shifts/", name="Late", start_time="16:00", end_time="10:00").status_code, 200)

    def test_subject_weekly_zero_and_unconfigured(self):
        extra = Subject.objects.create(school=self.school, name_bn="বাংলা", subject_code="BN")
        self.assertEqual(self.post("teaching/", **self.fields, subject=extra.pk, subject_type="optional",
                                   weekly_periods="0").status_code, 302)
        self.assertEqual(ClassSubject.objects.get(subject=extra).weekly_periods, 0)
        self.assertIsNone(self.course.weekly_periods)

    def test_school_schedule(self):
        data = dict(academic_year=self.year.pk, shift=self.shift.pk, period_count=5, duration_minutes=45,
                    start_time="08:30", break_after=2, break_duration=15, base=0)
        for updates in ({"break_after": 5}, {"duration_minutes": 58}, {"break_after": ""}):
            self.assertEqual(self.post("periods/", **(data | updates)).status_code, 200)
        self.assertEqual(self.post("periods/", **data).status_code, 302)
        self.assertEqual(list(PeriodSetting.objects.get().periods())[2][1].strftime("%H:%M"), "10:15")
        self.assertContains(self.client.get("/office/academics/periods/"), "10:15")

    def test_mapping_preview_and_atomic_replay(self):
        target = AcademicYear.objects.create(school=self.school, name="2027", start_date="2027-01-01",
                                             end_date="2027-12-31")
        body = dict(source=self.year.pk, target=target.pk)
        token = self.post("mapping/", **body).context["fingerprint"]
        self.assertEqual(ClassSection.objects.count(), 1)
        self.place.capacity = 32
        self.place.save()
        self.assertEqual(self.post("mapping/", **body, operation="apply", fingerprint=token, confirm="yes").status_code, 200)
        token = self.post("mapping/", **body).context["fingerprint"]
        for _ in range(2):
            self.assertEqual(self.post("mapping/", **body, operation="apply", fingerprint=token,
                                       confirm="yes").status_code, 302)
        self.assertEqual(ClassSection.objects.get(academic_year=target).capacity, 32)
        self.assertEqual(ClassSubject.objects.filter(academic_year=target).count(), 1)
        self.assertEqual(OutboxEvent.objects.filter(source_module="M12").count(), 2)

    @skipUnless(connection.vendor == "postgresql", "physical academic constraints")
    def test_scope_path_integrity(self):
        grant_row = Permission.objects.create(module_code="TEST", action_code="teach", scope_kind="class_subject")
        rp = RolePermission.objects.create(school=self.school, role=self.role, permission=grant_row)
        link = UserRole.objects.get(user=self.user)
        scope = dict(school=self.school, user_role=link, role_permission=rp, role=self.role, class_section=self.place)
        wrong_grade = SchoolClass.objects.create(school=self.school, name_bn="অন্য", level_order=8)
        wrong = ClassSubject.objects.create(**(self.context | {"grade": wrong_grade}), subject=self.subject,
                                            subject_type="optional")
        for field in ({"class_subject": wrong}, {"class_subject": None},
                      {"class_subject": self.course, "role": Role.objects.create(school=self.school, name="other")}):
            with self.assertRaises(IntegrityError), transaction.atomic():
                GrantScope.objects.create(**(scope | field))
        GrantScope.objects.create(**scope, class_subject=self.course)
        with self.assertRaises(IntegrityError), transaction.atomic():
            ClassSection.objects.create(**(self.context | {"school": self.other}), capacity=1)
