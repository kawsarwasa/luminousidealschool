from django.contrib.auth import authenticate, get_user_model
from django.db import IntegrityError, transaction
from django.test import TestCase
from schools.models import School

class IdentityFoundationTests(TestCase):
    def setUp(self):
        self.school = School.objects.create(name_bn="পরীক্ষা", address="Test")
        self.other = School.objects.create(name_bn="দ্বিতীয়", address="Test")
        self.User = get_user_model()

    def test_pending_identity_is_not_credentialed(self):
        user = self.User.objects.create_user("Student", self.school, "student")
        self.assertFalse(user.is_active)
        self.assertFalse(user.has_usable_password())
        self.assertFalse(user.is_superuser)
        self.assertIsNone(authenticate(username="Student", password="anything"))

    def test_case_insensitive_uniqueness_per_school(self):
        self.User.objects.create_user("Student", self.school, "student")
        with self.assertRaises(IntegrityError), transaction.atomic():
            self.User.objects.create(username="student", school=self.school, user_type="student")
        self.User.objects.create_user("student", self.other, "student")

    def test_database_activation_guard(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            self.User.objects.create(username="invalid", school=self.school, user_type="staff", is_active=True)

    def test_no_implicit_activation(self):
        with self.assertRaises(ValueError):
            self.User.objects.create_user("invalid", self.school, "staff", password="notallowed")
