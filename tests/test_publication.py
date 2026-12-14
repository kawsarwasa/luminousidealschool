from datetime import timedelta

from django.db import IntegrityError, transaction
from django.test import Client, TestCase, override_settings
from django.utils import timezone

from accounts.models import RolePermission, User, UserRole
from cms.models import Item, Schedule, Version
from cms.services import run_schedule
from .test_operator import OperatorFixture
from .test_students import StudentFixture


class DashboardTests(StudentFixture, TestCase):
    actions = StudentFixture.actions + ["M03:dashboard_overview","M03:student_statistics",
        "M03:student_distribution","M03:academic_summary","M03:seat_availability","M03:admission_statistics"]

    def test_legacy_entry_points_and_live_totals(self):
        guest = Client()
        for path in ("/dashboard/","/dashboard.html"):
            self.assertRedirects(guest.get(path),"/login/")
            result = self.client.get(path)
            self.assertEqual(result.status_code,200)
            self.assertIn("no-store",result["Cache-Control"])
            self.assertNotContains(result,"1,248")
            self.assertNotContains(result,"Student A")
            self.assertEqual(result.context["chart"]["total"],0)
        self.send_student(self.body)
        result = self.client.get("/dashboard/")
        self.assertEqual(result.context["chart"]["total"],1)
        self.assertEqual(result.context["vacancies"][0][1],39)
        self.assertNotContains(result,"00123")
        self.assertNotContains(result,"0123456789")
        RolePermission.objects.filter(permission__action_code="student_distribution").delete()
        self.assertNotContains(self.client.get("/dashboard/"),"শ্রেণিভিত্তিক শিক্ষার্থী")
        self.assertEqual(self.client.get("/dashboard/?year="+str(self.year.pk)).status_code,403)
        self.client.post("/logout/")
        self.assertRedirects(self.client.get("/dashboard.html"),"/login/")


class PublicationTests(OperatorFixture,TestCase):
    actions = ["M02:"+verb for verb in ("preview_content","notice_management","save_content_draft",
        "publish_content","schedule_publication","cancel_scheduled_publication","unpublish_content",
        "testimonials","edit_page","create_page","multilingual_content","search_filter")]

    def setUp(self):
        super().setUp()
        self.sign_in()
        reviewer = User.objects.create_user("reviewer", self.school, User.Identity.UNLINKED_ADMIN)
        reviewer.is_active = True
        reviewer.force_password_change = False
        reviewer.activated_at = timezone.now()
        reviewer.set_password(self.password)
        reviewer.save()
        UserRole.objects.create(school=self.school,user=reviewer,role=self.role)
        self.reviewer = Client()
        self.sign_in(self.reviewer,reviewer)
        self.guest = Client()
        self.body = dict(kind="notice",action="draft",slug="sample",title_bn="পরীক্ষার নতুন নোটিশ",
                         text_bn="<script>private()</script> নতুন ঘোষণা")
        self.assertEqual(self.client.post("/office/cms/", self.body).status_code,302)
        self.item = Item.objects.get()
        self.url = f"/office/cms/{self.item.pk}/"
        self.public = "/pages/sample/"

    def change(self, action, result=302, **data):
        response = self.reviewer.post(self.url, dict(action=action,revision=self.item.revision,**data))
        self.assertEqual(response.status_code,result)
        self.item.refresh_from_db()

    def test_versions_and_public_privacy(self):
        self.assertContains(self.client.get("/office/cms/?q=নোটিশ"), self.body["title_bn"])
        self.assertEqual(self.guest.get(self.public).status_code,404)
        self.assertNotContains(self.guest.get("/"),self.body["title_bn"])
        self.assertEqual(self.client.post(self.url,dict(action="publish",revision=1)).status_code,403)
        self.change("publish")
        for path in ("/","/notices/",self.public,"/en/","/en/pages/sample/","/en/notices/"):
            self.assertContains(self.guest.get(path),self.body["title_bn"])
        self.assertContains(self.guest.get(self.public),"&lt;script&gt;")
        self.assertNotContains(self.guest.get(self.public),"<script>private")
        self.assertEqual(self.client.post(self.url,dict(self.body,title_bn="গোপন খসড়া",revision=2)).status_code,302)
        self.assertNotContains(self.guest.get("/"),"গোপন খসড়া")
        self.change("publish",200)
        self.assertContains(self.guest.get("/"),self.body["title_bn"])
        self.change("publish")
        self.assertContains(self.guest.get("/"),"গোপন খসড়া")
        self.assertEqual(Version.objects.count(),2)
        with self.assertRaises(IntegrityError),transaction.atomic():
            Version.objects.all().update(change_summary="changed")
        with override_settings(LUMINOUS_SCHOOL_ID=str(self.other.pk)):
            self.assertEqual(self.guest.get(self.public).status_code,404)
        self.change("unpublish")
        self.assertEqual(self.guest.get(self.public).status_code,404)

    def test_schedule_revocation_expiry_and_idempotency(self):
        later = timezone.now()+timedelta(days=1)
        self.change("schedule",200,start=later.isoformat(),expiry=later.isoformat())
        self.change("schedule",start=later.isoformat())
        job = Schedule.objects.get()
        self.assertFalse(run_schedule(job.pk))
        self.change("cancel")
        self.assertFalse(run_schedule(job.pk))
        self.change("schedule",start=later.isoformat())
        job = Schedule.objects.get(execution_status="pending")
        Schedule.objects.filter(pk=job.pk).update(scheduled_at=timezone.now()-timedelta(minutes=1))
        self.assertTrue(run_schedule(job.pk))
        self.assertFalse(run_schedule(job.pk))
        self.assertEqual(self.guest.get(self.public).status_code,200)
        Item.objects.update(published_at=timezone.now()-timedelta(hours=2),
                            published_expires_at=timezone.now()-timedelta(hours=1))
        self.assertEqual(self.guest.get(self.public).status_code,404)
        self.item.refresh_from_db()
        self.change("schedule",start=later.isoformat())
        job = Schedule.objects.get(execution_status="pending")
        Schedule.objects.filter(pk=job.pk).update(scheduled_at=timezone.now()-timedelta(minutes=1))
        RolePermission.objects.filter(permission__action_code="publish_content").delete()
        self.assertFalse(run_schedule(job.pk))
        self.assertEqual(self.guest.get(self.public).status_code,404)

    def test_consent_required_and_duplicate_slug_denied(self):
        self.assertEqual(self.client.post("/office/cms/",self.body).status_code,200)
        self.assertEqual(self.client.post("/office/cms/",dict(self.body,slug="feedback",kind="testimonial")).status_code,302)
        self.item = Item.objects.get(slug="feedback")
        self.url = f"/office/cms/{self.item.pk}/"
        self.change("publish",200)
        self.assertEqual(self.guest.get("/pages/feedback/").status_code,404)
