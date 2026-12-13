from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
import secrets
from threading import Barrier
from unittest import skipUnless
from unittest.mock import patch

from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.twofactor.totp import TOTP
from django.contrib.sessions.models import Session
from django.core.exceptions import ImproperlyConfigured, PermissionDenied
from django.db import close_old_connections, connection, connections
from django.test import TestCase, TransactionTestCase, override_settings
from django.utils import timezone

from accounts.mfa import seal_totp_seed, verify_enrolled_totp
from accounts.models import AuthenticationChallenge, MfaCredential
from .test_primary_verification import PrimaryFixture


class TotpFixture(PrimaryFixture):
    def setUp(self):
        super().setUp()
        keyring = override_settings(MFA_ENCRYPTION_KEYS=[Fernet.generate_key()])
        keyring.enable()
        self.addCleanup(keyring.disable)
        self.seed = secrets.token_bytes(20)
        self.credential = MfaCredential(school=self.school, user=self.user, status="active", verified_at=timezone.now())
        self.credential.credential_reference = seal_totp_seed(self.credential, self.seed)
        self.credential.save()
        self.authenticator = TOTP(self.seed, 6, hashes.SHA1(), 30)

    def prove(self, token, code=None, credential=None):
        if code is None:
            code = self.authenticator.generate(timezone.now().timestamp()).decode("ascii")
        return verify_enrolled_totp(token=token, code=code, credential_id=credential or self.credential.pk,
                                    peer_address="192.0.2.1")


@override_settings(PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
class EnrolledTotpTests(TotpFixture, TestCase):
    def test_consumes_context_rejects_replay_and_never_creates_session(self):
        token = self.verify()
        now = timezone.now()
        with patch("accounts.mfa.timezone.now", return_value=now):
            self.assertEqual(self.prove(token), self.credential.pk)
            with self.assertRaises(PermissionDenied):
                self.prove(token)
            with self.assertRaises(PermissionDenied):
                self.prove(self.verify())
        self.assertFalse(Session.objects.exists())
        self.assertEqual(AuthenticationChallenge.objects.filter(consumed_at__isnull=False).count(), 1)

    def test_rejects_swapped_ciphertext_and_missing_key(self):
        duplicate = MfaCredential.objects.create(school=self.school, user=self.user, status="active",
            verified_at=timezone.now(), credential_reference=self.credential.credential_reference)
        token = self.verify()
        with self.assertRaises(PermissionDenied):
            self.prove(token, credential=duplicate.pk)
        with self.settings(MFA_ENCRYPTION_KEYS=[]), self.assertRaises(ImproperlyConfigured):
            self.prove(token)

    def test_expiry_revocation_and_password_change_invalidate_challenge(self):
        token = self.verify()
        with patch("accounts.mfa.timezone.now", return_value=timezone.now() + timedelta(minutes=6)), self.assertRaises(PermissionDenied):
            self.prove(token)
        self.user.password_changed_at = timezone.now()
        self.user.save()
        with self.assertRaises(PermissionDenied):
            self.prove(token)
        token = self.verify()
        self.policy.authorization_revision += 1
        self.policy.save()
        with self.assertRaises(PermissionDenied):
            self.prove(token)

    def test_mfa_is_independently_rate_limited(self):
        token = self.verify()
        for _ in range(5):
            with self.assertRaises(PermissionDenied):
                self.prove(token, "bad")
        with self.assertRaises(PermissionDenied):
            self.prove(token)
        self.assertFalse(AuthenticationChallenge.objects.filter(consumed_at__isnull=False).exists())


@skipUnless(connection.vendor == "postgresql", "requires PostgreSQL row locking")
@override_settings(PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
class ConcurrentTotpTests(TotpFixture, TransactionTestCase):
    def test_one_step_has_only_one_success_across_two_challenges(self):
        tokens = [self.verify(), self.verify()]
        code = self.authenticator.generate(timezone.now().timestamp()).decode("ascii")
        barrier = Barrier(2)
        def attempt(token):
            close_old_connections()
            try:
                barrier.wait(timeout=10)
                self.prove(token, code)
                return True
            except PermissionDenied:
                return False
            finally:
                connections.close_all()
        with ThreadPoolExecutor(max_workers=2) as executor:
            self.assertEqual(sorted(executor.map(attempt, tokens)), [False, True])
