import importlib
import json
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

from django.apps import apps
from django.core.management import call_command
from django.core.management.base import CommandError
from django.db import IntegrityError, connection, transaction
from django.db.models.deletion import ProtectedError
from django.test import TestCase
from django.utils import timezone

from schools.forms import SchoolIdentityForm
from schools.models import EducationBoard, School


class SchoolIdentityTests(TestCase):
    identity = {"name_bn": "পরীক্ষা বিদ্যালয়", "address": "পরীক্ষার ঠিকানা"}

    def test_minimal_and_conditional_fields(self):
        self.assertTrue(SchoolIdentityForm(self.identity).is_valid())
        form = SchoolIdentityForm(self.identity, requires_eiin=True, requires_board=True, requires_english=True)
        self.assertFalse(form.is_valid())
        self.assertEqual(set(form.errors), {"name_en", "eiin", "board"})

    def test_board_and_eiin_survive_storage(self):
        board = EducationBoard.objects.create(code="TEST", name_bn="পরীক্ষা")
        form = SchoolIdentityForm({**self.identity, "eiin": "001234", "board": board.pk})
        self.assertTrue(form.is_valid(), form.errors)
        school = form.save()
        school.refresh_from_db()
        self.assertEqual(school.eiin, "001234")
        self.assertEqual(school.board, board)
        with self.assertRaises(ProtectedError):
            board.delete()
        with self.assertRaises(IntegrityError), transaction.atomic():
            School.objects.create(**self.identity, eiin="001234")

    def test_required_values_whitespace_year_and_email(self):
        form = SchoolIdentityForm({"name_bn": " ", "address": "  ", "email": "invalid",
                                   "established_year": timezone.localdate().year + 1})
        self.assertEqual(set(form.errors), {"name_bn", "address", "established_year", "email"})

    def test_legacy_optional_eiin_and_invalid_legacy_year(self):
        School.objects.create(**self.identity)
        check = importlib.import_module("schools.migrations.0002_school_identity").check_existing_identities
        check(apps, connection.schema_editor())
        School.objects.create(**self.identity, established_year=timezone.localdate().year + 1)
        with self.assertRaises(RuntimeError):
            check(apps, connection.schema_editor())
        self.assertEqual(School.objects.count(), 2)

    def test_contact_phone(self):
        self.assertTrue(SchoolIdentityForm({**self.identity, "phone": "+880 (2) 1234-5678"}).is_valid())
        self.assertIn("phone", SchoolIdentityForm({**self.identity, "phone": "not a number"}).errors)

    def test_read_only_command(self):
        with TemporaryDirectory() as tmp:
            profile = Path(tmp, "school.json")
            profile.write_text(json.dumps(self.identity), encoding="utf-8")
            call_command("check_school_identity", profile, stdout=StringIO())
            self.assertFalse(School.objects.exists())
            with self.assertRaises(CommandError):
                call_command("check_school_identity", profile, require_board=True)
            profile.write_text(json.dumps({**self.identity, "eiin": 1234}), encoding="utf-8")
            with self.assertRaises(CommandError):
                call_command("check_school_identity", profile)
