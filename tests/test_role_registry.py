from io import StringIO
import json
from unittest import skipUnless

from django.core.management import call_command
from django.db import IntegrityError, connection, transaction
from django.test import TestCase

from accounts.models import Permission, Role, RolePermission, User, UserRole
from schools.models import School


class RoleRegistryTests(TestCase):
    def setUp(self):
        self.school = School.objects.create(name_bn="পরীক্ষা", address="Fixture")
        self.other = School.objects.create(name_bn="অন্য", address="Fixture")

    def test_review_is_read_only_with_source_counts(self):
        report = StringIO()
        call_command("check_permission_registry", stdout=report)
        counts = json.loads(report.getvalue())
        self.assertEqual((counts["master_actions"], counts["role_grants"], counts["non_grantable"]), (839, 733, 106))
        self.assertEqual(counts["approval_workflows"], 19)
        self.assertEqual(counts["mfa_source_classifications"]["M05_BASELINE_OR_INSTITUTION_POLICY"], 605)
        for model in (Permission, Role, RolePermission, UserRole):
            self.assertFalse(model.objects.exists())

    def test_dynamic_name_school_uniqueness_and_no_implicit_grants(self):
        first = Role.objects.create(school=self.school, name="Office")
        with self.assertRaises(IntegrityError), transaction.atomic():
            Role.objects.create(school=self.school, name="office")
        Role.objects.create(school=self.other, name="Office")
        first.name = "Office coordinator"
        first.save()
        self.assertFalse(first.rolepermission_set.exists())

    @skipUnless(connection.vendor == "postgresql", "requires physical PostgreSQL composite FKs")
    def test_cross_school_role_and_permission_assignments_are_rejected(self):
        user = User.objects.create_user("test", self.school, User.Identity.STAFF)
        role = Role.objects.create(school=self.other, name="Fixture")
        permission = Permission.objects.create(module_code="TEST", action_code="test", scope_kind="school")
        with self.assertRaises(IntegrityError), transaction.atomic():
            UserRole.objects.create(school=self.school, user=user, role=role)
        with self.assertRaises(IntegrityError), transaction.atomic():
            UserRole.objects.create(school=self.other, user=user, role=role)
        with self.assertRaises(IntegrityError), transaction.atomic():
            RolePermission.objects.create(school=self.school, role=role, permission=permission)
