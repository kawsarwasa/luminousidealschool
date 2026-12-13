from django.db import models
from django.db.models.functions import Lower

from core.models import SchoolScopedModel, TimestampedModel


class Role(SchoolScopedModel):
    name = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    retired_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "roles"
        constraints = [
            models.UniqueConstraint("school", Lower("name"), name="roles_school_name_ci"),
            models.UniqueConstraint(fields=["school", "id"], name="roles_school_id_target"),
            models.CheckConstraint(condition=~models.Q(name=""), name="roles_name_nonempty"),
        ]


class Permission(TimestampedModel):
    class Scope(models.TextChoices):
        SCHOOL = "school", "School"
        CLASS_SECTION = "class_section", "Class and section"
        CLASS_SUBJECT = "class_subject", "Class and subject"
        OWN_PROFILE = "own_profile", "Own profile"
        OWNER_OBJECT = "owner_object", "Owned object"

    module_code = models.CharField(max_length=12)
    action_code = models.CharField(max_length=60)
    description = models.TextField(null=True, blank=True)
    scope_kind = models.CharField(max_length=24, choices=Scope.choices)
    requires_privileged_mfa = models.BooleanField(default=False)
    is_enabled = models.BooleanField(default=True)

    class Meta:
        db_table = "permissions"
        constraints = [
            models.UniqueConstraint(fields=["module_code", "action_code"], name="permissions_module_action"),
            models.CheckConstraint(condition=models.Q(scope_kind__in=["school", "class_section", "class_subject",
                                                                       "own_profile", "owner_object"]),
                                   name="permissions_known_scope"),
        ]


class UserRole(SchoolScopedModel):
    user = models.ForeignKey("accounts.User", on_delete=models.PROTECT)
    role = models.ForeignKey(Role, on_delete=models.PROTECT)

    class Meta:
        db_table = "user_roles"
        constraints = [
            models.UniqueConstraint(fields=["school", "user", "role"], name="user_roles_school_assignment"),
        ]


class RolePermission(SchoolScopedModel):
    role = models.ForeignKey(Role, on_delete=models.PROTECT)
    permission = models.ForeignKey(Permission, on_delete=models.PROTECT)
    can_delegate = models.BooleanField(default=False)

    class Meta:
        db_table = "role_permissions"
        constraints = [
            models.UniqueConstraint(fields=["school", "role", "permission"], name="role_permissions_school_grant"),
        ]
