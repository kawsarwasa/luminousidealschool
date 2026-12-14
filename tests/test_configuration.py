from datetime import date
from unittest import skipUnless
from unittest.mock import patch

from django.db import IntegrityError, connection, transaction
from django.test import Client, TestCase, override_settings
from django.utils import timezone

from accounts.models import CriticalEvent, User, UserRole
from schools.calendar import calendar_summary
from schools.models import (AcademicYear, ChangeRequest, ConfigurationVersion, DocumentTemplate,
                            Holiday, Medium, OutboxEvent, SchoolSettings, WorkingDay)
from .test_operator import OperatorFixture


@override_settings(SCHOOL_HOLIDAY_TYPES={"school": "বিদ্যালয়"}, SCHOOL_DOCUMENT_SIZES={"report": ["A4"]})
class SettingsTests(OperatorFixture, TestCase):
    actions = ["M04:" + a for a in (
        "view_school_profile edit_school_information save_configuration_draft read_configuration_history "
        "submit_configuration review_configuration approve_configuration apply_configuration "
        "view_academic_years create_academic_year activate_academic_year manage_academic_mediums "
        "set_default_medium view_academic_calendar configure_weekly_working_days add_holiday remove_cancel_holiday "
        "manage_localization_settings create_template_draft preview_document_template").split()]

    def setUp(self):
        super().setUp()
        self.sign_in()

    def post(self, page, **kwargs):
        return self.client.post("/office/settings/" + page, {"base": 0, **kwargs})

    def create_year(self):
        self.assertEqual(self.post("years/", name="Session", start_date="2026-01-01",
                                   end_date="2026-12-31").status_code, 302)
        return AcademicYear.objects.get()

    def submit(self):
        change = ChangeRequest.objects.get()
        self.url = f"/office/changes/{change.pk}/"
        self.payload = {"fingerprint": change.payload_hash, "confirm": "yes"}
        self.assertEqual(self.client.get(self.url).status_code, 200)
        self.assertEqual(self.client.post(self.url, {**self.payload, "action": "submit"}).status_code, 302)
        self.assertEqual(self.client.post(self.url, {**self.payload, "action": "approve"}).status_code, 403)
        reviewer = User.objects.create_user("reviewer", self.school, User.Identity.UNLINKED_ADMIN)
        reviewer.set_password(self.password)
        reviewer.is_active, reviewer.activated_at, reviewer.force_password_change = True, timezone.now(), False
        reviewer.save()
        UserRole.objects.create(user=reviewer, school=self.school, role=self.role)
        second = Client()
        self.sign_in(second, reviewer)
        self.assertEqual(second.post(self.url, {**self.payload, "action": "approve"}).status_code, 302)
        self.payload["action"] = "apply"

    def test_identity_four_eyes_immutable_and_idempotent(self):
        self.assertEqual(self.post("profile/", name_bn="বিদ্যালয়", address="ঢাকা", eiin="00012").status_code, 302)
        self.submit()
        self.school.refresh_from_db()
        self.assertIsNone(self.school.eiin)
        with patch("schools.workflow.event", side_effect=RuntimeError):
            with self.assertRaises(RuntimeError):
                self.client.post(self.url, self.payload)
        self.school.refresh_from_db()
        self.assertIsNone(self.school.eiin)
        self.assertFalse(ConfigurationVersion.objects.exists())
        for _ in range(2):
            self.assertEqual(self.client.post(self.url, self.payload).status_code, 302)
        self.school.refresh_from_db()
        self.assertEqual(self.school.eiin, "00012")
        self.assertEqual(OutboxEvent.objects.filter(event_type="InstitutionIdentityChanged").count(), 1)
        self.assertEqual(ConfigurationVersion.objects.count(), 1)
        self.assertEqual(ChangeRequest.objects.get().actions.count(), 4)

    def test_stale_change_and_hash_tampering(self):
        self.post("profile/", name_bn="নতুন", address="ঢাকা")
        self.submit()
        self.assertEqual(self.client.post(self.url, {**self.payload, "fingerprint": "bad"}).status_code, 200)
        self.assertEqual(self.post("locale/", default_language="en", document_language="bn",
                                  date_format="DD/MM/YYYY", time_format="24h").status_code, 302)
        self.assertEqual(self.client.post(self.url, self.payload).status_code, 200)
        self.school.refresh_from_db()
        self.assertEqual(self.school.name_bn, "পরীক্ষা")
        self.assertEqual(ChangeRequest.objects.get().status, "approved")

    def test_new_year_activation_and_previous_year(self):
        year = self.create_year()
        previous = AcademicYear.objects.create(school=self.school, name="Previous", start_date="2025-01-01",
                                               end_date="2025-12-31", status="active")
        self.assertEqual(self.post("years/", action="activate", year_id=year.pk).status_code, 302)
        self.submit()
        self.assertEqual(self.client.post(self.url, self.payload).status_code, 302)
        previous.refresh_from_db()
        self.assertEqual(previous.status, "inactive")
        self.assertEqual(AcademicYear.objects.get(status="active"), year)

    def test_medium_validation_and_apply(self):
        self.assertEqual(self.post("medium/", enabled=["BN_VERSION"], default="EN_VERSION").status_code, 200)
        self.assertEqual(self.post("medium/", enabled=["BN_VERSION", "EN_MEDIUM"], default="BN_VERSION").status_code, 302)
        self.submit()
        self.assertFalse(Medium.objects.exists())
        self.assertEqual(self.client.post(self.url, self.payload).status_code, 302)
        self.assertEqual(SchoolSettings.objects.get().default_medium.code, "BN_VERSION")
        self.assertEqual(Medium.objects.filter(is_enabled=True).count(), 2)

    def test_calendar_overlap_weekend_and_cancellation(self):
        y = self.create_year()
        path = f"calendar/?year={y.pk}"
        self.assertEqual(self.post(path, action="week", days=[]).status_code, 200)
        self.assertFalse(WorkingDay.objects.exists())
        self.assertEqual(self.post(path, action="week", days=[0, 1, 2, 3, 4]).status_code, 302)
        self.assertEqual(WorkingDay.objects.count(), 7)
        for base, a, b in [(1, 2, 5), (2, 5, 6)]:
            response = self.post(path, action="holiday", base=base, title="বন্ধ", holiday_type="school",
                                 start_date=f"2026-01-0{a}", end_date=f"2026-01-0{b}")
            self.assertEqual(response.status_code, 302)
        self.assertEqual(calendar_summary(y, date(2026, 1, 1), date(2026, 1, 7)), {"total": 7, "working": 2, "lost": 3})
        self.assertEqual(self.post(path, action="cancel", base=3,
                                   holiday_id=Holiday.objects.earliest("start_date").pk).status_code, 302)
        self.assertEqual(calendar_summary(y, date(2026, 1, 1), date(2026, 1, 7))["lost"], 2)
        self.assertEqual(self.client.get("/office/settings/" + path).status_code, 200)

    def test_pages_and_safe_template_preview(self):
        for key in ("profile", "years", "medium", "templates", "calendar", "locale", "changes"):
            self.assertEqual(self.client.get(f"/office/settings/{key}/").status_code, 200)
        self.assertEqual(self.post("templates/", document_type="report", name="Report", paper_size="A4",
                                   header="<b>draft</b>").status_code, 302)
        self.assertFalse(DocumentTemplate.objects.get().is_default)
        self.assertContains(self.client.get("/office/settings/templates/"), "&lt;b&gt;draft&lt;/b&gt;")

    @skipUnless(connection.vendor == "postgresql", "PostgreSQL guards")
    def test_physical_guards(self):
        year = self.create_year()
        with self.assertRaises(IntegrityError), transaction.atomic():
            WorkingDay.objects.create(school=self.other, academic_year=year, weekday=2, is_working=True)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Holiday.objects.create(school=self.school, academic_year=year, start_date="2026-12-31", end_date="2027-01-01")
        with self.assertRaises(IntegrityError), transaction.atomic():
            CriticalEvent.objects.all().delete()

    def test_return_requires_remarks_and_revision_retains_history(self):
        self.post("profile/", name_bn="মূল", address="ঢাকা")
        change = ChangeRequest.objects.get()
        url = f"/office/changes/{change.pk}/"
        body = {"fingerprint": change.payload_hash}
        self.client.post(url, {**body, "action": "submit"})
        self.assertEqual(self.client.post(url, {**body, "action": "return"}).status_code, 200)
        self.client.post(url, {**body, "action": "return", "remarks": "Check name"})
        path = f"profile/?revise={change.pk}"
        self.assertContains(self.client.get("/office/settings/" + path), "মূল")
        self.assertEqual(self.post(path, name_bn="সংশোধিত", address="ঢাকা", revise=change.pk,
                                   old_hash=change.payload_hash).status_code, 302)
        change.refresh_from_db()
        self.assertEqual((change.revision_number, change.status), (2, "draft"))
        self.assertNotEqual(change.payload_hash, body["fingerprint"])
        self.assertEqual(change.actions.get(action="draft", revision_number=1).revision_snapshot["name_bn"], "মূল")
        self.assertEqual(change.actions.get(action="draft", revision_number=2).revision_snapshot["name_bn"], "সংশোধিত")

    def test_revoked_reviewer_authority_blocks_apply(self):
        self.post("profile/", name_bn="প্রস্তাব", address="ঢাকা")
        self.submit()
        UserRole.objects.filter(user__username="reviewer").delete()
        self.assertEqual(self.client.post(self.url, self.payload).status_code, 403)
        self.assertFalse(ConfigurationVersion.objects.exists())
