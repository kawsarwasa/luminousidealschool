from datetime import timedelta
from unittest.mock import patch
from uuid import uuid4

from django.db import IntegrityError, transaction
from django.test import TestCase, override_settings
from django.utils import timezone

from academics.models import ClassSubject, SchoolClass, Subject
from accounts.models import RolePermission
from students.models import Enrollment, Guardian, Receipt, Roll, Student, StudentSequence, StudentSubject
from students.services import REGISTER
from .test_academic import AcademicFixture


class StudentFixture(AcademicFixture):
    actions = sorted(REGISTER | {"M06:" + key for key in (
        "view_search_students", "view_student_profile", "view_current_enrollment", "view_enrolled_subjects",
        "view_authorized_guardian_details", "assign_optional_subject")})

    def setUp(self):
        super().setUp()
        config = override_settings(SCHOOL_GENDERS={"female":"ছাত্রী"}, SCHOOL_RELATIONSHIPS={"mother":"মা"},
            DIRECT_STUDENT_REGISTRATION=True, ADMISSION_HOLD_HOURS=24, ADMISSION_MANUAL_REVIEW=True)
        config.enable()
        self.addCleanup(config.disable)
        self.today = timezone.localdate()
        self.year.start_date = self.today - timedelta(days=30)
        self.year.end_date = self.today + timedelta(days=60)
        self.year.status = "active"
        self.year.save()
        self.body = dict(operation=str(uuid4()), name_bn="নমুনা", name_en="Example",
            date_of_birth="2015-05-02", birth_registration_no="০০১২৩", gender="female",
            present_address="নমুনা ঠিকানা", guardian_name="অভিভাবক", guardian_phone="০১২৩৪৫৬৭৮৯",
            relationship="mother", place=str(self.place.pk))
        self.other = dict(self.body, name_bn="অন্য", name_en="Second", operation=str(uuid4()), birth_registration_no="321")

    def send_student(self, body, expected=302):
        response = self.client.post("/office/students/", body)
        self.assertEqual(response.status_code, expected, response.context["form"].errors if response.status_code==200 else "")
        return response


class StudentTests(StudentFixture, TestCase):
    def test_idempotency_roll_history_guardian_and_scoped_detail(self):
        self.send_student(dict(self.body, roll=9))
        self.send_student(dict(self.body, roll=9))
        self.send_student(dict(self.body, roll=10), 200)
        self.assertEqual(Student.objects.get().birth_registration_no, "00123")
        self.assertEqual(Student.objects.get().student_code, "ST-000001")
        self.assertEqual(Guardian.objects.get().phone, "0123456789")
        self.assertEqual(StudentSubject.objects.get().class_subject, self.course)
        self.assertEqual(Receipt.objects.count(), 1)
        detail = "/office/students/%s/" % Student.objects.get().pk
        self.assertContains(self.client.get(detail), "0123456789")
        RolePermission.objects.filter(permission__action_code="view_authorized_guardian_details").delete()
        self.assertNotContains(self.client.get(detail), "0123456789")
        self.send_student(dict(self.other, guardian=str(Guardian.objects.get().pk)), 200)
        Enrollment.objects.update(status="cancelled")
        self.send_student(dict(self.other, roll=9), 200)
        self.send_student(self.other)
        self.assertEqual(Guardian.objects.count(), 2)
        self.assertEqual(sorted(Roll.objects.values_list("roll_no", flat=True)), [9,10])
        with self.assertRaises(IntegrityError), transaction.atomic():
            Roll.objects.all().delete()

    def test_duplicate_and_rollback(self):
        with patch("students.services.trace", side_effect=IntegrityError):
            self.send_student(self.body, 200)
        for model in (StudentSequence, Guardian, Student, Roll, Enrollment, Receipt):
            self.assertFalse(model.objects.exists())
        self.send_student(self.body)
        self.send_student(dict(self.other, birth_registration_no="00123"), 200)
        self.send_student(dict(self.other, name_en="EXAMPLE"), 200)
        self.place.capacity = 1
        self.place.save()
        self.send_student(self.other, 200)
        self.assertEqual(Student.objects.count(), 1)

    def test_subject_and_grant_required(self):
        grade = SchoolClass.objects.create(school=self.school, name_bn="অন্য", level_order=7)
        other_subject = Subject.objects.create(school=self.school, name_bn="অন্য", subject_code="X")
        extra = ClassSubject.objects.create(**dict(self.context,grade=grade), subject=other_subject, subject_type="optional")
        self.send_student(dict(self.body, optional=extra.pk), 200)
        self.course.status = "inactive"
        self.course.save()
        self.send_student(self.body, 200)
        self.course.status = "active"
        self.course.save()
        RolePermission.objects.filter(permission__action_code="assign_validate_roll").delete()
        self.send_student(self.body, 403)
        self.assertFalse(Student.objects.exists())
