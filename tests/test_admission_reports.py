from datetime import timedelta
from uuid import uuid4

from django.test import TestCase

from accounts.models import CriticalEvent, RolePermission
from admissions.reports import DOWNLOAD, MANUAL, ONLINE, spreadsheet_text
from admissions.services import ONLINE_READ
from .test_admissions import AdmissionFixture


class AdmissionReports(AdmissionFixture, TestCase):
    actions = AdmissionFixture.actions + [MANUAL, ONLINE, ONLINE_READ, *DOWNLOAD["MANUAL"], *DOWNLOAD["ONLINE"]]

    def setUp(self):
        super().setUp()
        self.approved()
        self.report = f"{self.url}{self.session.pk}/report/"
        self.data = dict(action="preview", source="MANUAL", grade=self.place.grade_id,
                         start=self.today, end=self.today)

    def preview(self, **changes):
        response = self.client.post(self.report, self.data | changes)
        self.assertEqual(response.status_code, 200)
        self.assertIn("no-store", response["Cache-Control"])
        return response.context

    def test_approval_conversion_and_download(self):
        self.assertContains(self.client.get(self.url), self.report)
        ctx = self.preview()
        self.assertEqual((ctx["total"], ctx["enrolled"]), (1, 0))
        self.assertEqual(self.preview(source="ONLINE")["total"], 0)
        self.assertEqual(self.preview(start="",end=self.today-timedelta(days=1))["total"], 0)
        self.assertEqual(self.preview(status="rejected")["total"], 0)
        old = self.data | dict(action="download", proof=ctx["proof"])
        self.assertEqual(self.second.post(self.report,old).status_code,409)
        self.assertEqual(self.client.post(self.report,old | {"start":""}).status_code,409)
        self.step("convert")
        self.assertEqual(self.client.post(self.report,old).status_code,409)
        ctx = self.preview()
        self.assertEqual((ctx["total"],ctx["enrolled"]),(1,1))
        csv = self.client.post(self.report,old | dict(proof=ctx["proof"]))
        self.assertEqual(csv.status_code,200)
        self.assertIn("no-store",csv["Cache-Control"])
        self.assertIn("text/csv",csv["Content-Type"])
        body = csv.content.decode("utf-8-sig")
        self.assertIn(",1,1",body)
        for field in ("name_en","guardian_name","guardian_phone","birth_registration_no"):
            self.assertNotIn(self.body[field],body)
        self.assertTrue(CriticalEvent.objects.filter(action="download_admission_report").exists())
        self.assertEqual(spreadsheet_text(" \t=1+1"),"'=1+1")

    def test_recheck_authority_and_invalid_filters(self):
        ctx = self.preview()
        RolePermission.objects.filter(permission__action_code="download_admission_report").delete()
        self.assertEqual(self.client.post(self.report,self.data | dict(action="download",proof=ctx["proof"])).status_code,403)
        self.assertFalse(self.preview().get("proof"))
        for change in [dict(source="all"),dict(grade=uuid4()),dict(start=self.today+timedelta(days=2))]:
            self.assertTrue(self.preview(**change)["form"].errors)
        RolePermission.objects.filter(permission__action_code__in=["generate_admission_report","find_online_applications"]).delete()
        self.assertEqual(self.client.get(self.report).status_code,403)
        self.assertNotContains(self.client.get(self.url),self.report)
