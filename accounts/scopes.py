from django.core.exceptions import ValidationError
from django.db import models

from core.models import SchoolScopedModel


class GrantScope(SchoolScopedModel):
    user_role = models.ForeignKey("accounts.UserRole", on_delete=models.PROTECT)
    role_permission = models.ForeignKey("accounts.RolePermission", on_delete=models.PROTECT)
    role = models.ForeignKey("accounts.Role", on_delete=models.PROTECT)
    class_section = models.ForeignKey("academics.ClassSection", on_delete=models.PROTECT)
    class_subject = models.ForeignKey("academics.ClassSubject", on_delete=models.PROTECT, null=True, blank=True)

    class Meta:
        db_table = "user_grant_scopes"
        constraints = [models.UniqueConstraint(fields=["user_role", "role_permission", "class_section", "class_subject"],
                                               nulls_distinct=False, name="scope_exact_grant")]

    def clean(self):
        super().clean()
        records = [self.user_role, self.role_permission, self.role, self.class_section, self.class_subject]
        if any(x and x.school_id != self.school_id for x in records):
            raise ValidationError("প্রতিষ্ঠান মিলছে না।")
        if not self.user_role.role_id == self.role_permission.role_id == self.role_id:
            raise ValidationError("একই রোলের অনুমতি প্রয়োজন।")
        scope = self.role_permission.permission.scope_kind
        if scope != ("class_subject" if self.class_subject_id else "class_section"):
            raise ValidationError("অনুমতির পরিসর সঠিক নয়।")
        if self.class_subject_id and not self.class_section.compatible(self.class_subject):
            raise ValidationError("শাখা ও বিষয় একই শ্রেণি, মাধ্যম, বিভাগ ও শিক্ষাবর্ষের হতে হবে।")
