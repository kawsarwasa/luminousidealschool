from base64 import b32decode
import hashlib
from io import StringIO
import json
from pathlib import Path
import tempfile
import uuid

from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.twofactor.totp import TOTP
from django.conf import settings
from django.core import mail
from django.core.management import call_command, CommandError
from django.test import TestCase, override_settings
from django.utils import timezone

from accounts.models import Permission, User
from accounts.registry_review import _read
from accounts.review import source_digest
from schools.models import School


@override_settings(SECURE_SSL_REDIRECT=False, DEFAULT_FROM_EMAIL="office@example.invalid",
                   EMAIL_HOST="test.invalid", EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
                   PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
class DeploymentTests(TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.review, self.plan = Path(tmp.name)/"review.json", Path(tmp.name)/"operators.json"
        school = str(uuid.uuid4())
        directory = settings.BASE_DIR / "docs/master/permissions/STEP_00.07_R1"
        entries = {row["action_key"]: None for row in _read(directory, "04_Grantable_Permission_Registry.csv")}
        entries["M04:view_school_profile"] = {"scope": "school", "privileged_mfa": True}
        self.review.write_text(json.dumps(dict(school_id=school, review_revision="fixture", reviewer="fixture",
            source_digest=source_digest(directory), decisions=entries, authority_decision="fixture", approved=True)))
        fingerprint = hashlib.sha256(self.review.read_bytes()).hexdigest()
        self.plan.write_text(json.dumps(dict(school_id=school, review_sha256=fingerprint, approval_reference="fixture",
            identity={"name_bn": "বিদ্যালয়", "address": "ঢাকা"}, operators=[dict(username="person",
            role="Operator", actions=["M04:view_school_profile"], email="user@example.invalid",
            verification_reference="fixture")])))
        runtime = override_settings(LUMINOUS_SCHOOL_ID=school, MFA_ENCRYPTION_KEYS=[Fernet.generate_key()],
            PERMISSION_REVIEW_FILE=str(self.review), PERMISSION_REVIEW_SHA256=fingerprint,
            BOOTSTRAP_SHA256=hashlib.sha256(self.plan.read_bytes()).hexdigest())
        runtime.enable()
        self.addCleanup(runtime.disable)

    def provision(self):
        with self.captureOnCommitCallbacks(execute=True):
            call_command("bootstrap_school", str(self.plan), "--apply", stdout=StringIO())

    def test_dry_run_pinning_and_initial_login_without_mock_grants(self):
        with self.captureOnCommitCallbacks(execute=True):
            call_command("bootstrap_school", str(self.plan), stdout=StringIO())
        self.assertFalse(School.objects.exists())
        self.assertFalse(mail.outbox)
        self.provision()
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(Permission.objects.count(), 1)
        self.assertFalse(User.objects.get().has_usable_password())
        with self.assertRaises(CommandError):
            self.provision()
        password = "verified account fixture password"
        token = mail.outbox[0].body.split("\n\n")[1]
        self.assertRedirects(self.client.post("/account/claim/", {"purpose": "activate", "token": token,
            "password": password, "confirm": password}), "/login/")
        response = self.client.post("/login/", {"username": "person", "password": password})
        totp = TOTP(b32decode(response.context["setup_key"]), 6, hashes.SHA1(), 30)
        code = totp.generate(timezone.now().timestamp()).decode()
        self.assertRedirects(self.client.post("/login/", {"stage": "verify", "code": code}), "/office/")
        self.assertContains(self.client.get("/office/settings/profile/"), "বিদ্যালয়")
        self.assertEqual(self.client.get("/office/settings/years/").status_code, 403)
        self.assertEqual(self.client.post("/office/settings/profile/", {"base": 0}).status_code, 403)

    def test_unpinned_plan_is_rejected(self):
        self.plan.write_text("{}")
        with self.assertRaises(CommandError):
            self.provision()
        self.assertFalse(User.objects.exists())

    def test_incomplete_review_cannot_seed(self):
        data = json.loads(self.review.read_bytes())
        data["decisions"].pop("M04:edit_holiday")
        self.review.write_text(json.dumps(data))
        with self.settings(PERMISSION_REVIEW_SHA256=hashlib.sha256(self.review.read_bytes()).hexdigest()):
            with self.assertRaises(CommandError):
                self.provision()
        self.assertFalse(Permission.objects.exists())
