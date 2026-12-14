from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from threading import Barrier
from unittest.mock import patch
from uuid import uuid4

from django.db import IntegrityError, connections
from django.test import Client, TestCase, TransactionTestCase
from django.utils import timezone

from accounts.models import User, UserRole
from admissions.models import Application, Confirmation, Hold, Quota, Session
from admissions.services import CAPTURE, CONVERT, DETAIL, VERIFY, grants, seats
from students.models import Enrollment, Receipt, Student
from .test_students import StudentFixture


class AdmissionFixture(StudentFixture):
    actions = sorted(set(StudentFixture.actions) | CAPTURE | CONVERT | DETAIL | VERIFY | grants(
        "edit_unconverted_application", "approve_application", "reject_application", "view_admission_overview", "view_seat_availability",
        "create_admission_session", "configure_session_seat_limits", "open_admission_session",
        "close_admission_session", "retry_conversion", "view_confirmed_admission"))

    def setUp(self):
        super().setUp()
        reviewer = User.objects.create_user("Reviewer", self.school, User.Identity.UNLINKED_ADMIN)
        reviewer.is_active = True
        reviewer.force_password_change = False
        reviewer.activated_at = timezone.now()
        reviewer.set_password(self.password)
        reviewer.save()
        UserRole.objects.create(school=self.school, user=reviewer, role=self.role)
        self.second = Client()
        self.sign_in(self.second, reviewer)
        self.place.capacity = 1
        self.place.save()
        self.url = "/office/admissions/"

    def setup_session(self):
        def post(action, **data):
            response = self.client.post(self.url, dict(data, action=action))
            self.assertEqual(response.status_code, 302, response.content.decode()[-1800:])
        post("new", academic_year=self.year.pk, title="নমুনা", start_date=self.today, end_date=self.year.end_date)
        self.session = Session.objects.get()
        post("quota", session=self.session.pk, class_section=self.place.pk, seat_limit=1)
        post("open", session=self.session.pk, revision=1)
        self.session.refresh_from_db()
        self.assertContains(self.client.get(self.url), "নতুন আবেদন")

    def step(self, action, expected=302, client=None, **data):
        body = dict(action=action, revision=self.app.revision, fingerprint=self.app.plans.get(reviewed_revision=self.app.revision).fingerprint,
                    reason="নমুনা নথি ১", operation=uuid4())
        client = client or (self.client if action in ("submit","convert") else self.second)
        result = client.post(self.url+str(self.app.pk)+"/", body | data)
        self.assertEqual(result.status_code, expected, result.content.decode()[-1500:])
        self.app.refresh_from_db()

    def approved(self):
        self.setup_session()
        url = self.url+str(self.session.pk)+"/new/"
        self.assertEqual(self.client.post(url, dict(self.body, guardian_phone="")).status_code, 200)
        self.assertFalse(Application.objects.exists())
        self.assertEqual(self.client.post(url, dict(self.body, source="ONLINE")).status_code, 302)
        self.assertEqual(self.client.post(url, self.body).status_code, 302)
        self.assertEqual(self.client.post(url, dict(self.body,name_en="changed")).status_code, 200)
        self.app = Application.objects.get()
        self.assertEqual(self.app.source, "MANUAL")
        self.step("submit")
        self.step("review", 403, client=self.client)
        self.step("review")
        self.step("verify", 200, fingerprint="old")
        self.step("verify")
        self.step("approve", 403, client=self.client)
        self.step("approve")
        self.assertEqual(self.app.status, "approved")
        self.assertFalse(Student.objects.exists())


class AdmissionTests(AdmissionFixture, TestCase):
    def test_hold_conversion_rollback_and_retry(self):
        self.approved()
        self.assertEqual(seats(self.place, Quota.objects.get()), dict(vacant=1,free=0,remaining=0,available=0))
        self.send_student(self.other, 200)
        self.client.post(self.url, dict(action="close", session=self.session.pk, revision=2))
        self.client.post(self.url, dict(action="finish", session=self.session.pk, revision=3))
        self.session.refresh_from_db()
        self.assertEqual(self.session.status, "closed")
        with patch("admissions.services.Confirmation.objects.create", side_effect=IntegrityError):
            self.step("convert", 200)
        self.assertFalse(Student.objects.exists())
        self.assertEqual(Hold.objects.get().status, "held")
        self.step("convert")
        self.step("convert")
        self.step("convert", 200, fingerprint="different")
        self.assertEqual(self.app.status, "confirmed")
        self.assertEqual(Hold.objects.get().status, "consumed")
        self.assertEqual(Confirmation.objects.get().student_id, Student.objects.get().pk)
        self.assertEqual(Receipt.objects.count(), 1)
        self.assertEqual(seats(self.place, Quota.objects.get())["remaining"], 0)
        self.client.post(self.url, dict(action="finish", session=self.session.pk, revision=3))
        self.session.refresh_from_db()
        self.assertEqual(self.session.status, "finalized")

    def test_return_and_revise_releases_hold_and_requires_fresh_review(self):
        self.approved()
        first = self.app.plans.get().fingerprint
        self.step("return")
        self.assertEqual(Hold.objects.get().status, "released")
        self.step("replan", client=self.client, roll="17")
        self.assertEqual(self.app.revision, 2)
        self.step("convert", 200, fingerprint=first)
        self.step("approve", 200)
        self.step("review")
        self.step("verify")
        self.step("approve")
        self.step("convert")
        self.assertEqual(Enrollment.objects.get().roll_no, 17)

    def test_expired_hold_does_not_guarantee_a_seat(self):
        self.approved()
        Hold.objects.update(expires_at=timezone.now()-timedelta(seconds=1))
        self.send_student(self.other)
        self.step("convert", 200)
        self.assertFalse(Confirmation.objects.exists())
        self.assertEqual(self.app.status, "approved")


class LastSeatTests(AdmissionFixture, TransactionTestCase):
    def test_two_operators_request_last_seat(self):
        barrier = Barrier(2)
        def send(client, data):
            try:
                barrier.wait(timeout=10)
                return client.post("/office/students/", data).status_code
            finally:
                connections.close_all()
        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(send, (self.client,self.second), (self.body,self.other)))
        self.assertEqual(sorted(results), [200,302])
        self.assertEqual(Enrollment.objects.count(), 1)
        self.assertEqual(Receipt.objects.count(), 1)
