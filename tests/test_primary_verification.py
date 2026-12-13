from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from threading import Barrier
from unittest import skipUnless
from unittest.mock import patch

from django.contrib.sessions.models import Session
from django.core.exceptions import PermissionDenied
from django.db import IntegrityError, close_old_connections, connection, connections, transaction
from django.test import TestCase, TransactionTestCase, override_settings
from django.utils import timezone

from accounts.models import AuthenticationChallenge, LoginEvent, SchoolSecurityPolicy, User
from accounts.primary import begin_password_verification, challenge_hash
from schools.models import School


class PrimaryFixture:
    password = "a synthetic fixture passphrase"

    def setUp(self):
        super().setUp()
        self.school = School.objects.create(name_bn="পরীক্ষা", address="Fixture")
        self.other = School.objects.create(name_bn="দ্বিতীয়", address="Fixture")
        self.policy = SchoolSecurityPolicy.objects.create(school=self.school, mfa_policy={})
        self.user = User.objects.create_user("Fixture", self.school, User.Identity.UNLINKED_ADMIN)
        self.user.set_password(self.password)
        self.user.activated_at = timezone.now()
        self.user.is_active = True
        self.user.save()
        settings = override_settings(LUMINOUS_SCHOOL_ID=str(self.school.id))
        settings.enable()
        self.addCleanup(settings.disable)

    def verify(self, password=None, username="fixture", source="192.0.2.1"):
        return begin_password_verification(username=username, password=self.password if password is None else password,
                                           peer_address=source)


@override_settings(PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
class PrimaryVerificationTests(PrimaryFixture, TestCase):
    def test_primary_verification_is_only_a_restricted_challenge(self):
        result = self.verify()
        record = AuthenticationChallenge.objects.get(context_hash=challenge_hash(result))
        self.assertNotEqual(record.context_hash, result)
        self.assertEqual(record.user_id, self.user.id)
        self.assertEqual(record.authorization_revision, self.policy.authorization_revision)
        self.assertEqual(record.expires_at - record.primary_verified_at, timedelta(minutes=10))
        self.assertFalse(Session.objects.exists())
        self.user.refresh_from_db()
        self.assertIsNone(self.user.last_login)

    def test_denied_attempts_commit_and_active_challenge_is_not_issued(self):
        for username, secret in (("missing", "incorrect"), ("Fixture", "incorrect")):
            with self.assertRaises(PermissionDenied):
                self.verify(secret, username)
        self.user.is_active = False
        self.user.save()
        with self.assertRaises(PermissionDenied):
            self.verify()
        self.assertEqual(LoginEvent.objects.filter(outcome="denied").count(), 3)
        self.assertFalse(AuthenticationChallenge.objects.exists())

    def test_scope_and_policy_missing_fail_closed(self):
        with self.settings(LUMINOUS_SCHOOL_ID=str(self.other.pk)), self.assertRaises(PermissionDenied):
            self.verify()
        with self.settings(LUMINOUS_SCHOOL_ID="bad-id"), self.assertRaises(PermissionDenied):
            self.verify()
        with self.assertRaises(PermissionDenied):
            self.verify(source="not-an-address")
        self.assertFalse(LoginEvent.objects.exists())

    def test_account_limit_from_multiple_origins_and_cooldown(self):
        start = timezone.now()
        for i in range(5):
            moment = start + timedelta(minutes=i)
            with patch("accounts.primary.timezone.now", return_value=moment), self.assertRaises(PermissionDenied):
                self.verify("wrong", source=f"192.0.2.{i+1}")
        with patch("accounts.primary.timezone.now", return_value=start + timedelta(minutes=18)), self.assertRaises(PermissionDenied):
            self.verify(source="192.0.2.90")
        with patch("accounts.primary.timezone.now", return_value=start + timedelta(minutes=19)):
            self.verify(source="192.0.2.90")
        self.assertEqual(LoginEvent.objects.count(), 6)

    def test_origin_limit_across_unknown_names(self):
        for i in range(5):
            with self.assertRaises(PermissionDenied):
                self.verify(username=f"missing{i}")
        with self.assertRaises(PermissionDenied):
            self.verify()
        self.assertEqual(LoginEvent.objects.count(), 5)
        self.verify(source="192.0.2.111")

    @skipUnless(connection.vendor == "postgresql", "requires physical PostgreSQL constraints")
    def test_cross_school_fk_and_append_only_log(self):
        self.verify()
        with self.assertRaises(IntegrityError), transaction.atomic():
            LoginEvent.objects.create(school=self.other, user=self.user, event_type="password",
                                      occurred_at=timezone.now(), outcome="verified")
        for change in (lambda: LoginEvent.objects.update(outcome="different"), lambda: LoginEvent.objects.all().delete()):
            with self.assertRaises(IntegrityError), transaction.atomic():
                change()


@skipUnless(connection.vendor == "postgresql", "requires PostgreSQL row locking")
@override_settings(PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
class ConcurrentPrimaryTests(PrimaryFixture, TransactionTestCase):
    def test_concurrent_requests_cannot_overrun_source_limit(self):
        start = Barrier(8)
        def attempt(i):
            close_old_connections()
            try:
                start.wait(timeout=10)
                with self.assertRaises(PermissionDenied):
                    self.verify(username=f"absent{i}")
            finally:
                connections.close_all()
        with ThreadPoolExecutor(max_workers=8) as executor:
            list(executor.map(attempt, range(8)))
        self.assertEqual(LoginEvent.objects.count(), 5)
        self.assertFalse(AuthenticationChallenge.objects.exists())
