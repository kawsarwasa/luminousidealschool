from base64 import b32decode
from datetime import timedelta
from unittest.mock import patch

from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.twofactor.totp import TOTP
from django.core.exceptions import PermissionDenied, ValidationError
from django.test import Client, TestCase, override_settings
from django.utils import timezone

from accounts.models import (CriticalEvent, LoginEvent, MfaCredential, PasswordResetToken,
                             Permission, Role, RolePermission, UserRole, UserSession)
from accounts.recovery import redeem, send_private_token
from .test_primary_verification import PrimaryFixture


class OperatorFixture(PrimaryFixture):
    actions = ["M04:view_school_profile"]

    def setUp(self):
        super().setUp()
        scoped = override_settings(SECURE_SSL_REDIRECT=False, MFA_ENCRYPTION_KEYS=[Fernet.generate_key()],
                                   PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
        scoped.enable()
        self.addCleanup(scoped.disable)
        self.user.force_password_change = False
        self.user.set_password(self.password)
        self.user.save()
        self.role = Role.objects.create(school=self.school, name="Test operator")
        self.grant(self.user, self.role, self.actions)
        self.review = patch("accounts.access.reviewed_actions",
                            return_value={k: ("school", True) for k in self.actions})
        self.review.start()
        self.addCleanup(self.review.stop)

    def grant(self, user, role, actions):
        UserRole.objects.create(school=self.school, role=role, user=user)
        for key in actions:
            module, action = key.split(":")
            p, _ = Permission.objects.get_or_create(module_code=module, action_code=action, scope_kind="school",
                                                     requires_privileged_mfa=True)
            RolePermission.objects.create(school=self.school, role=role, permission=p)

    def begin(self, client=None, user=None):
        response = (client or self.client).post("/login/", {"username": (user or self.user).username,
                                                            "password": self.password})
        self.assertTrue(response.context.get("verify"))
        return response

    def sign_in(self, client=None, user=None):
        client = client or self.client
        raw = self.begin(client, user).context["setup_key"]
        code = TOTP(b32decode(raw), 6, hashes.SHA1(), 30).generate(timezone.now().timestamp()).decode()
        key = client.session.session_key
        response = client.post("/login/", {"stage": "verify", "code": code})
        self.assertRedirects(response, "/office/")
        self.assertNotEqual(client.session.session_key, key)
        return code


class LoginTests(OperatorFixture, TestCase):
    def test_missing_review_prevents_even_setup(self):
        self.review.stop()
        response = self.client.post("/login/", {"username": self.user.username, "password": self.password})
        self.assertTrue(response.context["error"])
        self.assertFalse(MfaCredential.objects.exists())
        self.assertEqual(self.client.get("/office/").status_code, 403)

    def test_restricted_setup_and_denial_persist(self):
        response = self.begin()
        self.assertIn("no-store", response.headers["Cache-Control"])
        self.assertEqual(self.client.get("/office/").status_code, 403)
        self.client.post("/login/", {"stage": "verify", "code": "invalid"})
        self.assertTrue(LoginEvent.objects.filter(event_type="totp", outcome="denied").exists())
        self.assertFalse(UserSession.objects.exists())
        self.assertEqual(MfaCredential.objects.get().status, "pending")
        self.user.refresh_from_db()
        self.assertIsNone(self.user.last_login)

    def test_enroll_logout_replay_and_csrf(self):
        now = timezone.now()
        with patch("accounts.operator_login.timezone.now", return_value=now):
            code = self.sign_in()
            self.assertEqual(self.client.get("/logout/").status_code, 405)
            self.assertEqual(Client(enforce_csrf_checks=True).post("/logout/").status_code, 403)
            self.client.post("/logout/")
            self.assertIsNotNone(UserSession.objects.get().revoked_at)
            self.assertEqual(self.client.get("/office/").status_code, 403)
            self.assertFalse(self.begin().context["setup_key"])
            result = self.client.post("/login/", {"stage": "verify", "code": code})
            self.assertTrue(result.context["error"])
            self.assertEqual(UserSession.objects.count(), 1)

    def test_recheck_scope_role_revision_and_idle_expiry(self):
        self.sign_in()
        p = Permission.objects.get()
        p.scope_kind = "class_subject"
        p.save()
        self.assertEqual(self.client.get("/office/").status_code, 403)
        p.scope_kind = "school"
        p.save()
        self.policy.authorization_revision += 1
        self.policy.save()
        self.assertEqual(self.client.get("/office/").status_code, 403)
        self.policy.authorization_revision -= 1
        self.policy.save()
        self.assertEqual(self.client.get("/office/").status_code, 200)
        with patch("accounts.access.timezone.now", return_value=timezone.now()+timedelta(minutes=31)):
            self.assertEqual(self.client.get("/office/").status_code, 403)
        RolePermission.objects.all().delete()
        self.assertEqual(self.client.get("/office/").status_code, 403)

    def test_reset_expires_replaces_revokes_and_preserves_mfa(self):
        self.sign_in()
        self.user.email = "fixture@example.invalid"
        self.user.email_verified_at = timezone.now()
        self.user.save()
        tokens = []
        for i in range(2):
            with self.captureOnCommitCallbacks(execute=True):
                send_private_token(user_id=self.user.pk, purpose="reset", deliver=lambda *args: tokens.append(args[2]))
        password = "a replacement phrase for tests"
        for purpose, raw in [("reset", tokens[0]), ("activate", tokens[1])]:
            with self.assertRaises(PermissionDenied):
                redeem(purpose=purpose, token=raw, password=password)
        with self.assertRaises(ValidationError):
            redeem(purpose="reset", token=tokens[1], password="short")
        redeem(purpose="reset", token=tokens[1], password=password)
        self.assertFalse(PasswordResetToken.objects.filter(token_hash__in=tokens).exists())
        self.assertEqual(self.client.get("/office/").status_code, 403)
        self.assertEqual(MfaCredential.objects.get().status, "active")
        self.assertTrue(CriticalEvent.objects.filter(action="reset").exists())
        with self.assertRaises(PermissionDenied):
            redeem(purpose="reset", token=tokens[1], password=password)
