from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.db import models
from django.db.models.functions import Lower
from django.db.models import Q
from core.models import SchoolScopedModel
from .access_models import Permission, Role, RolePermission, UserRole  # register access models

class UserManager(BaseUserManager):
    def create_user(self, username, school, user_type, password=None, **extra):
        if not username or not school or user_type not in User.Identity.values:
            raise ValueError("Username, school and valid identity type are required")
        if extra.get("is_active") or extra.get("activated_at"):
            raise ValueError("Activation requires the approved activation service")
        user = self.model(username=self.model.normalize_username(username).strip(),
                          school=school, user_type=user_type, **extra)
        if not user.username:
            raise ValueError("Username is required")
        # No usable credential until the approved secure activation workflow.
        if password is not None:
            raise ValueError("Use the approved activation service")
        user.set_unusable_password()
        user.full_clean()
        user.save(using=self._db)
        return user

    def get_by_natural_key(self, username):
        # No implicit school selection and no generic authentication path.
        raise self.model.DoesNotExist

class User(AbstractBaseUser, SchoolScopedModel):
    class Identity(models.TextChoices):
        STUDENT = "student", "Student"
        STAFF = "staff", "Staff"
        UNLINKED_ADMIN = "unlinked_admin", "Unlinked administrator"

    username = models.CharField(max_length=150)
    password = models.CharField(max_length=255, db_column="password_hash")
    email = models.EmailField(max_length=254, null=True, blank=True)
    mobile = models.CharField(max_length=32, null=True, blank=True)
    is_active = models.BooleanField(default=False)
    force_password_change = models.BooleanField(default=True)
    password_changed_at = models.DateTimeField(null=True, blank=True)
    user_type = models.CharField(max_length=20, choices=Identity.choices)
    activated_at = models.DateTimeField(null=True, blank=True)
    email_verified_at = models.DateTimeField(null=True, blank=True)
    mfa_required = models.BooleanField(default=False)
    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = ["school", "user_type"]
    objects = UserManager()

    class Meta:
        db_table = "users"
        constraints = [
            models.UniqueConstraint(Lower("username"), "school", name="users_school_username_ci_uniq"),
            models.UniqueConstraint(fields=["school", "id"], name="users_school_id_target"),
            models.CheckConstraint(condition=Q(is_active=False) | Q(activated_at__isnull=False),
                                   name="users_active_requires_activation"),
            models.CheckConstraint(condition=Q(user_type__in=["student", "staff", "unlinked_admin"]),
                                   name="users_valid_identity"),
        ]

    @property
    def is_staff(self):
        return False

    @property
    def is_superuser(self):
        return False


class SchoolSecurityPolicy(SchoolScopedModel):
    mfa_policy = models.JSONField()
    self_approval_policy = models.JSONField(default=dict)
    authorization_revision = models.PositiveBigIntegerField(default=1)

    class Meta:
        db_table = "school_security_policies"
        constraints = [
            models.UniqueConstraint(fields=["school"], name="security_policy_one_per_school"),
            models.CheckConstraint(condition=Q(authorization_revision__gte=1), name="security_revision_positive"),
        ]


class LoginEvent(SchoolScopedModel):
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.PROTECT)
    event_type = models.CharField(max_length=40)
    occurred_at = models.DateTimeField()
    outcome = models.CharField(max_length=20)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    reason_code = models.CharField(max_length=60, null=True, blank=True)

    class Meta:
        db_table = "login_events"
        indexes = [
            models.Index(fields=["school", "event_type", "ip_address", "-occurred_at"], name="login_source_recent"),
            models.Index(fields=["school", "event_type", "user", "-occurred_at"], name="login_user_recent"),
        ]


class AuthenticationChallenge(SchoolScopedModel):
    user = models.ForeignKey(User, on_delete=models.PROTECT)
    context_hash = models.CharField(max_length=128, unique=True)
    purpose = models.CharField(max_length=32)
    stage = models.CharField(max_length=32)
    authorization_revision = models.PositiveBigIntegerField()
    primary_verified_at = models.DateTimeField(null=True, blank=True)
    expires_at = models.DateTimeField()
    mfa_expires_at = models.DateTimeField(null=True, blank=True)
    consumed_at = models.DateTimeField(null=True, blank=True)
    revoked_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "authentication_challenges"
        constraints = [
            models.CheckConstraint(condition=Q(authorization_revision__gte=1), name="challenge_revision_positive"),
            models.CheckConstraint(condition=Q(mfa_expires_at__isnull=True) | Q(mfa_expires_at__lte=models.F("expires_at")),
                                   name="challenge_mfa_deadline"),
        ]


class MfaCredential(SchoolScopedModel):
    user = models.ForeignKey(User, on_delete=models.PROTECT)
    credential_reference = models.CharField(max_length=255)
    status = models.CharField(max_length=20, default="pending")
    last_accepted_step = models.BigIntegerField(null=True, blank=True)
    verified_at = models.DateTimeField(null=True, blank=True)
    revoked_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "mfa_credentials"
        constraints = [
            models.CheckConstraint(condition=Q(status="pending", verified_at__isnull=True, revoked_at__isnull=True)
                                   | Q(status="active", verified_at__isnull=False, revoked_at__isnull=True)
                                   | Q(status="revoked", revoked_at__isnull=False), name="mfa_valid_lifecycle"),
        ]


from .security_models import CriticalEvent, PasswordResetToken, UserSession
from .scopes import GrantScope
