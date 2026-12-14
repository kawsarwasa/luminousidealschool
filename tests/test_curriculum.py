from django.test import Client, TestCase
from django.utils import timezone

from accounts.models import User, UserRole
from curriculum.models import Chapter, Curriculum, CurriculumSubject, Review, Syllabus, Topic
from schools.models import OutboxEvent
from .test_academic import AcademicFixture


class CurriculumTests(AcademicFixture, TestCase):
    actions = AcademicFixture.actions + ["M13:" + key for key in (
        "curriculum_hierarchy_report read_version_history preview_syllabus create_curriculum_version "
        "add_curriculum_subject_mapping add_chapter add_topic create_syllabus_draft save_syllabus_draft "
        "select_topics select_chapters submit_exact_version_for_review review_curriculum approve_curriculum "
        "review_syllabus approve_syllabus reject_curriculum reject_syllabus clone_curriculum_to_new_version "
        "publish_approved_syllabus create_new_syllabus_version supersede_published_syllabus").split()]

    def setUp(self):
        super().setUp()
        self.second = Client()
        user = User.objects.create_user("review", self.school, User.Identity.UNLINKED_ADMIN)
        user.is_active, user.activated_at, user.force_password_change = True, timezone.now(), False
        user.set_password(self.password)
        user.save()
        UserRole.objects.create(school=self.school, role=self.role, user=user)
        self.sign_in(self.second, user)
        self.add("curriculum", name="প্রাথমিক", version="V1", medium=self.medium.pk)
        self.root = Curriculum.objects.get()
        self.add("subjects", curriculum=self.root.pk, grade=self.grade.pk, subject=self.subject.pk)
        self.link = CurriculumSubject.objects.get()
        self.add("chapters", curriculum_subject=self.link.pk, title="সংখ্যা", chapter_no="১", sort_order=1)
        self.chapter = Chapter.objects.get()
        self.add("topics", chapter=self.chapter.pk, title="যোগ", sort_order=0)
        self.topic = Topic.objects.get()

    def add(self, page, expected=302, **values):
        url = f"/office/curriculum/{page}/"
        result = self.client.post(url, values)
        self.assertEqual(result.status_code, expected, result.context["form"].errors if result.status_code == 200 else None)
        self.assertEqual(self.client.get(url).status_code, 200)

    def decide(self, obj, action, client=None, expected=302, **extra):
        obj.refresh_from_db()
        url = f"/office/curriculum/{obj._meta.model_name}/{obj.pk}/"
        self.assertEqual(self.client.get(url).status_code, 200)
        response = (client or self.client).post(url, dict(action=action, revision=obj.updated_at.isoformat(),
            fingerprint=obj.review_fingerprint or "", **extra))
        self.assertEqual(response.status_code, expected, response.context.get("error") if response.status_code == 200 else None)
        obj.refresh_from_db()

    def test_review_publish_supersede_exact_content(self):
        self.decide(self.root, "submit")
        self.decide(self.root, "approve", expected=403)
        self.decide(self.root, "approve", self.second)
        self.add("topics", 200, chapter=self.chapter.pk, title="অন্য", sort_order=1)
        fields = dict(academic_year=self.year.pk, curriculum_subject=self.link.pk, title="বার্ষিক")
        self.add("syllabus", 200, **fields, chapters=[self.chapter.pk], topics=[self.topic.pk])
        self.assertFalse(Syllabus.objects.exists())
        self.add("syllabus", **fields, chapters=[self.chapter.pk])
        first = Syllabus.objects.get()
        self.decide(first, "publish", expected=200)
        self.decide(first, "submit")
        self.decide(first, "approve", self.second)
        self.decide(first, "publish")
        self.add("syllabus", **fields, topics=[self.topic.pk])
        second = Syllabus.objects.get(version=2)
        self.decide(second, "submit")
        self.decide(second, "approve", self.second)
        self.decide(second, "publish")
        first.refresh_from_db()
        self.assertEqual(first.status, "superseded")
        self.assertEqual(first.full_chapters.get().chapter, self.chapter)
        self.assertEqual(second.partial_topics.get().topic, self.topic)
        self.assertEqual(OutboxEvent.objects.filter(event_type="SyllabusVersionPublished").count(), 2)

    def test_changed_hierarchy_invalidates_review(self):
        self.decide(self.root, "submit")
        Topic.objects.filter(pk=self.topic.pk).update(title="changed")
        self.decide(self.root, "approve", self.second, expected=200)
        self.assertEqual(self.root.status, "review")
        self.assertFalse(Review.objects.filter(decision="approve").exists())

    def test_return_and_independent_clone(self):
        self.decide(self.root, "submit")
        self.decide(self.root, "reject", self.second, expected=200)
        self.decide(self.root, "reject", self.second, reason="সংশোধন প্রয়োজন")
        self.decide(self.root, "submit")
        self.decide(self.root, "approve", self.second)
        self.decide(self.root, "clone", version="V2")
        copy = Curriculum.objects.get(version="V2")
        self.assertEqual(copy.parent_version, self.root)
        self.assertEqual(copy.status, "draft")
        self.assertNotEqual(copy.links.get().chapters.get().topics.get().pk, self.topic.pk)
