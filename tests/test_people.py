from datetime import timedelta

from django.test import Client, TestCase
from django.utils import timezone

from accounts.models import User, UserRole
from hr.models import Appointment, Department, Designation, EmploymentType, LeaveType, Entitlement, Leave
from hr.services import remaining
from staff.models import Staff, Teacher, Assignment
from staff.views import PAGES
from .test_academic import AcademicFixture


class PeopleTests(AcademicFixture, TestCase):
    actions = sorted(set(AcademicFixture.actions) | {k for row in PAGES.values() for k in row[2:4] if k}
                     | {"M09:create_initial_appointment", "M09:approve_leave", "M09:review_leave_eligibility",
                        "M09:view_leave_balance", "M09:reject_leave"})

    def send(self, key, expected=302, **data):
        result = self.client.post(f"/office/people/{key}/", data)
        self.assertEqual(result.status_code, expected, result.content.decode()[-2000:] if result.status_code==200 else "")

    def setUp(self):
        super().setUp()
        self.send("departments", name="শিক্ষা")
        self.send("employment", name="পূর্ণকালীন")
        self.send("designations", name="শিক্ষক", staff_type="teacher", department=Department.objects.get().pk)
        self.body = dict(name_bn="পরীক্ষা", name_en="First", phone="01234567", nid="০০১২৩৪",
            designation=Designation.objects.get().pk, employment_type=EmploymentType.objects.get().pk,
            joining_date="2024-01-01", mediums=[self.medium.pk])
        self.send("teachers", **self.body)

    def test_shared_staff_sequence_and_assignment(self):
        for page in PAGES:
            self.assertEqual(self.client.get(f"/office/people/{page}/").status_code, 200)
        self.assertEqual(Staff.objects.get().nid, "001234")
        self.assertEqual(Staff.objects.get().staff_code, "STF-000001")
        self.send("teachers", 200, **(self.body | dict(nid="001234", phone="1234", name_bn="অন্য")))
        self.assertEqual(Staff.objects.count(), 1)
        self.send("designations", name="অফিসার", staff_type="employee")
        self.send("employees", **(self.body | dict(nid="987", phone="01232", name_bn="অন্য",
            designation=Designation.objects.get(staff_type="employee").pk)))
        self.assertEqual(Staff.objects.get(staff_type="employee").staff_code, "STF-000002")
        self.assertEqual(Appointment.objects.count(), 2)
        teacher = Teacher.objects.get()
        body = dict(teacher=teacher.pk, class_subject=self.course.pk, class_section=self.place.pk,
                    effective_from="2026-02-01")
        self.send("assignments", 200, **body)
        self.send("subjects", teacher=teacher.pk, subject=self.subject.pk)
        self.send("assignments", **body)
        self.send("assignments", 200, **body)
        self.assertEqual(Assignment.objects.count(), 1)

    def test_separate_leave_authority_and_balance(self):
        self.send("types", name="ছুটি", applicable_staff_type="all", day_count_policy="calendar")
        self.send("allowance", staff=Staff.objects.get().pk, academic_year=self.year.pk,
                  leave_type=LeaveType.objects.get().pk, entitled_days="3")
        allowance = Entitlement.objects.get()
        self.send("leave", entitlement=allowance.pk, start_date="2026-03-01", end_date="2026-03-02")
        leave = Leave.objects.get()
        self.assertEqual(remaining(allowance), 3)
        decision = dict(target=leave.pk, revision=leave.updated_at.isoformat(), decision="approve")
        self.send("leave", 403, **decision)
        reviewer = User.objects.create_user("review", self.school, User.Identity.UNLINKED_ADMIN)
        reviewer.set_password(self.password)
        reviewer.is_active, reviewer.activated_at, reviewer.force_password_change = True, timezone.now(), False
        reviewer.save()
        UserRole.objects.create(user=reviewer, school=self.school, role=self.role)
        second = Client()
        self.sign_in(second, reviewer)
        self.assertEqual(second.post("/office/people/leave/", decision).status_code, 302)
        self.assertEqual(remaining(allowance), 1)
        self.send("leave", entitlement=allowance.pk, start_date="2026-03-03", end_date="2026-03-04")
        new = Leave.objects.get(status="pending")
        decision.update(target=new.pk, revision=new.updated_at.isoformat())
        self.assertEqual(second.post("/office/people/leave/", decision).status_code, 200)
        self.assertEqual(remaining(allowance), 1)

    def test_qualifications_limits_and_teaching_calendar(self):
        from schools.models import WorkingDay
        from staff.models import Availability, Workload, Qualification
        degree = dict(staff=Staff.objects.get().pk, degree="BSc", institution="Test", passing_year=2020)
        self.send("employee-education", 200, **degree)
        self.send("teacher-education", **degree)
        self.assertEqual(Qualification.objects.count(), 1)
        base = dict(teacher=Teacher.objects.get().pk, academic_year=self.year.pk, effective_from="2026-01-01")
        self.send("limits", 200, **base, max_daily_periods=5, max_weekly_periods=4)
        self.send("limits", **base, max_daily_periods=5, max_weekly_periods=25)
        self.send("limits", 200, **base, max_daily_periods=3, max_weekly_periods=20)
        self.assertEqual(Workload.objects.count(), 1)
        body = dict(base, weekday=0, start_time="09:00", end_time="11:00", availability_type="available")
        self.send("availability", 200, **body)
        for day in range(7):
            WorkingDay.objects.create(school=self.school, academic_year=self.year, weekday=day, is_working=day<5)
        self.send("availability", 200, **dict(body, weekday=5))
        self.send("availability", **body)
        self.send("availability", 200, **dict(body, start_time="10:00", end_time="12:00"))
        self.send("availability", **dict(body, start_time="11:00", end_time="12:00"))
        self.assertEqual(Availability.objects.count(), 2)
