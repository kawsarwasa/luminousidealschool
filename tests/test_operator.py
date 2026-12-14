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
        self.assertRedirects(response, "/dashboard/" if "M03:dashboard_overview" in self.actions else "/office/")
        self.assertNotEqual(client.session.session_key, key)
        return code


class LoginTests(OperatorFixture, TestCase):
    @override_settings(DEBUG=True, DEMO_MODE=True)
    def test_localhost_and_demo_label_alone_never_disable_mfa(self):
        response = self.client.post("/login/", {
            "username": self.user.username, "password": self.password, "password_demo": "1",
        }, REMOTE_ADDR="127.0.0.1")
        self.assertTrue(response.context["verify"])
        self.assertFalse(response.context["password_demo"])
        self.assertFalse(UserSession.objects.exists())
        self.assertEqual(self.client.get("/office/").status_code, 403)

    @override_settings(DEBUG=True, DEMO_MODE=True, DEMO_PASSWORD_DATABASE="luminous_demo_test")
    def test_demo_proof_is_local_and_bound_to_launch_and_user(self):
        data = {"username": self.user.username, "password": self.password}
        with patch("accounts.access.connection") as db, override_settings(DEMO_PASSWORD_USERS=(self.user.pk,)):
            db.settings_dict = {"NAME": "luminous_demo_test", "HOST": "127.0.0.1"}
            self.assertEqual(self.client.post("/login/", dict(data, password="wrong")).status_code, 200)
            self.assertFalse(UserSession.objects.exists())
            self.assertRedirects(self.client.post("/login/", data), "/office/")
            session = UserSession.objects.get()
            self.assertIsNone(session.mfa_credential_id)
            self.assertIsNone(session.mfa_verified_at)
            self.assertFalse(MfaCredential.objects.exists())
            self.assertEqual(self.client.get("/office/", REMOTE_ADDR="192.0.2.1").status_code, 403)
            for option in (dict(DEBUG=False), dict(DEMO_MODE=False), dict(DEMO_PASSWORD_USERS=()),
                           dict(DEMO_PASSWORD_DATABASE="luminous_demo_different")):
                with override_settings(**option):
                    self.assertEqual(self.client.get("/office/").status_code, 403)
            self.assertEqual(self.client.get("/office/").status_code, 200)
            self.client.post("/logout/")
            self.assertEqual(self.client.get("/office/").status_code, 403)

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


@override_settings(DEFAULT_FROM_EMAIL="school@example.invalid", EMAIL_HOST="mail.invalid",
                   EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
class RecoveryDeliveryTests(OperatorFixture, TestCase):
    def test_generic_replies_lease_and_retry(self):
        from django.core import mail
        from schools.models import EventDelivery
        from accounts.reset_delivery import dispatch_one
        self.user.email = "fixture@example.invalid"
        self.user.email_verified_at = timezone.now()
        self.user.save()
        for username in ("unknown", self.user.username, self.user.username):
            response = self.client.post("/account/forgot/", {"username": username})
            self.assertContains(response, "যাচাইকৃত ইমেইলে কোড পাঠানো হবে")
        self.assertEqual(EventDelivery.objects.count(), 1)
        with patch("accounts.reset_delivery.deliver", side_effect=RuntimeError("private")) as failing:
            self.assertTrue(dispatch_one())
            previous = failing.call_args.args[2]
        task = EventDelivery.objects.get()
        self.assertEqual((task.status, task.last_error_code), ("retry", "transport_failure"))
        self.assertFalse(dispatch_one())
        with patch("accounts.reset_delivery.timezone.now", return_value=task.next_retry_at + timedelta(seconds=1)):
            self.assertTrue(dispatch_one())
        self.assertFalse(dispatch_one())
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn(previous, mail.outbox[0].body)
        redeem(purpose="reset", token=previous, password="independent new test phrase")
        self.assertEqual(EventDelivery.objects.get().status, "processed")


class DirectoryTests(OperatorFixture, TestCase):
    actions = ["M05:" + grant for grant in (
        "view_search_roles create_role edit_role remove_role view_search_users view_module_action_registry "
        "read_authorized_sessions view_login_history revoke_authorized_session").split()]

    def setUp(self):
        super().setUp()
        self.sign_in()

    def test_list_pagination_redaction_and_default_deny_role(self):
        for page in ("roles", "users", "permissions", "sessions", "logins"):
            result = self.client.get(f"/office/access/{page}/")
            self.assertEqual(result.status_code, 200)
            for secret in (UserSession.objects.get().session_key_hash, self.user.password,
                           self.client.session.session_key, MfaCredential.objects.get().credential_reference):
                self.assertNotContains(result, secret)
        url = "/office/access/roles/"
        self.assertEqual(self.client.post(url, {"action": "save", "name": "New"}).status_code, 302)
        role = Role.objects.get(name="New")
        self.assertFalse(role.rolepermission_set.exists())
        previous = role.updated_at.isoformat()
        link = url + "?role=" + str(role.pk)
        self.assertEqual(self.client.post(link, {"action": "save", "name": "Other", "revision": previous}).status_code, 302)
        self.assertEqual(self.client.post(link, {"action": "save", "name": "Stale", "revision": previous}).status_code, 200)
        role.refresh_from_db()
        self.assertEqual(role.name, "Other")
        self.assertEqual(self.client.post(link, {"action": "retire", "confirm": "yes", "reason": "fixture",
                                                 "revision": role.updated_at.isoformat()}).status_code, 302)
        role.refresh_from_db()
        self.assertIsNotNone(role.retired_at)

    def test_used_role_and_other_school_protected(self):
        url = "/office/access/roles/?role="
        other = Role.objects.create(school=self.other, name="Hidden")
        self.assertEqual(self.client.get(url+str(other.pk)).status_code, 404)
        self.client.post(url + str(self.role.pk), {"action": "retire", "confirm": "yes", "reason": "fixture",
                                                   "revision": self.role.updated_at.isoformat()})
        self.role.refresh_from_db()
        self.assertIsNone(self.role.retired_at)
        self.assertEqual(self.client.get("/office/").status_code, 200)
