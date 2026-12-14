from datetime import timedelta
from unittest.mock import patch
from uuid import uuid4

from django.db import IntegrityError
from django.test import Client, TestCase, override_settings
from django.utils import timezone

from accounts.models import RolePermission
from admissions.models import Application, Hold, SubmissionEvidence, TrackingToken
from admissions.reports import DOWNLOAD, ONLINE
from admissions.services import ONLINE_READ, ONLINE_REVIEW
from cms.models import Item, Version
from students.models import Student
from .test_admissions import AdmissionFixture


class OnlineAdmissionTests(AdmissionFixture,TestCase):
    actions = AdmissionFixture.actions + [ONLINE_READ,ONLINE_REVIEW,ONLINE,*DOWNLOAD["ONLINE"]]

    def setUp(self):
        super().setUp()
        self.setup_session()
        self.guest = Client()
        self.form_url = f"/admission/apply/{self.session.pk}/"
        self.track_url = "/admission/track/"
        self.item = Item.objects.create(school=self.school,content_type="admission",created_by=self.user,slug="terms")
        self.terms = Version.objects.create(school=self.school,content_item=self.item,created_by=self.user,
            version_number=1,content_snapshot={"bn":{"title":"শর্ত","text":"নমুনা ঘোষণা"}})
        self.item.publication_status = "published"
        self.item.published_version = self.item.draft_version = self.terms
        self.item.published_at = timezone.now()
        self.item.save()
        self.opts = dict(sessions={str(self.session.pk):True}, requires_files=False, declaration="terms",
            submit_per_minute=10,track_per_minute=10,tracking_hours=24)
        config = override_settings(ONLINE_ADMISSION=self.opts)
        config.enable()
        self.addCleanup(config.disable)
        self.data = dict(self.body,accept="on",declaration=self.terms.pk)

    def submit(self):
        response = self.guest.post(self.form_url,self.data)
        self.assertEqual(response.status_code,200)
        self.assertContains(response,"আবেদন জমা হয়েছে")
        self.assertIn("no-store",response["Cache-Control"])
        self.app = Application.objects.get()
        self.assertEqual(self.app.source,"ONLINE")
        self.assertTrue(self.app.declaration_accepted)
        self.assertFalse(self.app.plans.exists())
        self.assertFalse(Hold.objects.exists())
        self.assertFalse(Student.objects.exists())
        self.secret = response.context["secret"]
        self.proof = dict(reference=self.app.application_no,secret=self.secret)
        self.assertNotEqual(self.secret, TrackingToken.objects.get().token_hash)
        self.assertEqual(SubmissionEvidence.objects.get().declaration_version_ref,str(self.terms.pk))

    def test_online_summary_is_independent_of_manual_permissions(self):
        self.submit()
        url = f"{self.url}{self.session.pk}/report/"
        data = dict(source="ONLINE",action="preview",status="submitted")
        self.assertTrue(self.client.post(url,data | dict(source="MANUAL")).context["form"].errors)
        preview = self.client.post(url,data)
        self.assertEqual(preview.context["total"],1)
        self.assertNotContains(preview,self.secret)
        payload = data | dict(action="download",proof=preview.context["proof"])
        response = self.client.post(url,payload)
        self.assertEqual(response.status_code,200)
        self.assertIn(b"ONLINE",response.content)
        for value in (self.secret,self.app.application_no,self.data["name_en"],self.data["guardian_phone"]):
            self.assertNotIn(value.encode(),response.content)
        RolePermission.objects.filter(permission__action_code="export_online_report").delete()
        self.assertEqual(self.client.post(url,payload).status_code,403)

    def test_submission_to_office_conversion(self):
        self.assertContains(self.guest.get("/"),"/admission/")
        self.assertContains(self.guest.get("/admission/"),self.form_url)
        self.assertContains(self.guest.get(self.form_url),"নমুনা ঘোষণা")
        self.assertEqual(self.guest.get(self.form_url)["Referrer-Policy"],"same-origin")
        self.submit()
        self.assertNotContains(self.guest.post(self.form_url,self.data),self.secret)
        self.assertNotContains(self.guest.post(self.form_url,dict(self.data,name_en="changed")),self.app.application_no)
        self.assertEqual(Application.objects.count(),1)
        url = self.url+str(self.app.pk)+"/"
        self.assertContains(self.client.get(url),"শাখা ও রোলের প্রস্তাব")
        self.assertEqual(self.client.post(url,dict(action="prepare",revision=1)).status_code,302)
        self.step("review",403,client=self.client)
        self.step("review")
        self.step("verify")
        self.step("approve")
        self.step("convert")
        self.assertEqual(Student.objects.count(),1)
        response = self.guest.post(self.track_url,self.proof)
        self.assertContains(response,"ভর্তি নিশ্চিত হয়েছে")
        for value in (self.secret,self.data["name_en"],self.data["guardian_phone"],self.data["guardian_name"],
                      "নমুনা নথি ১",Student.objects.get().student_code):
            self.assertNotContains(response,value)
        self.assertIn("no-store",response["Cache-Control"])

    def test_proof_expiry_and_unknown_are_indistinguishable(self):
        self.submit()
        for data in (dict(reference=self.app.application_no),dict(self.proof,reference="missing"),
                     dict(self.proof,secret="wrong")):
            self.assertContains(self.guest.post(self.track_url,data),"যাচাই করা যায়নি")
        TrackingToken.objects.update(expires_at=timezone.now()-timedelta(seconds=1))
        self.assertContains(self.guest.post(self.track_url,self.proof),"যাচাই করা যায়নি")
        RolePermission.objects.filter(permission__action_code="find_online_applications").delete()
        self.assertNotContains(self.client.get(self.url),self.app.application_no)
        self.assertEqual(self.client.get(self.url+str(self.app.pk)+"/").status_code,404)

    def test_reject_unpublished_unsupported_and_rollback(self):
        for change in ({"requires_files":True},{"sessions":{}},{"tracking_hours":0}):
            with override_settings(ONLINE_ADMISSION=self.opts|change):
                self.assertEqual(self.guest.get(self.form_url).status_code,404)
        for change in ({"accept":""},{"declaration":uuid4()},{"source":"MANUAL"},{"roll":9}):
            self.guest.post(self.form_url,self.data|change)
            self.assertFalse(Application.objects.exists())
        with patch("admissions.public.issue",side_effect=IntegrityError):
            self.assertContains(self.guest.post(self.form_url,self.data),"জমা হয়নি")
        self.assertFalse(Application.objects.exists())
        self.assertFalse(SubmissionEvidence.objects.exists())
        self.item.publication_status="unpublished"
        self.item.save()
        self.assertEqual(self.guest.post(self.form_url,self.data).status_code,404)

    def test_rate_and_csrf(self):
        self.assertEqual(Client(enforce_csrf_checks=True).post(self.form_url,self.data).status_code,403)
        with override_settings(ONLINE_ADMISSION=self.opts|{"track_per_minute":1}):
            self.assertEqual(self.guest.post(self.track_url,{}).status_code,200)
            self.assertEqual(self.guest.post(self.track_url,{},HTTP_X_FORWARDED_FOR="192.0.2.1").status_code,429)
