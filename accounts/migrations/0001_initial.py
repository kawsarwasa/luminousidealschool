import uuid
from django.db import migrations, models
import django.db.models.deletion
from django.db.models.functions import Lower

class Migration(migrations.Migration):
    initial = True
    dependencies = [("schools", "0001_initial")]
    operations = [
        migrations.CreateModel(
            name="User",
            fields=[
                ("last_login", models.DateTimeField(blank=True, null=True, verbose_name="last login")),
                ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("username", models.CharField(max_length=150)),
                ("password", models.CharField(db_column="password_hash", max_length=255)),
                ("email", models.EmailField(blank=True, max_length=254, null=True)),
                ("mobile", models.CharField(blank=True, max_length=32, null=True)),
                ("is_active", models.BooleanField(default=False)),
                ("force_password_change", models.BooleanField(default=True)),
                ("password_changed_at", models.DateTimeField(blank=True, null=True)),
                ("user_type", models.CharField(choices=[("student","Student"),("staff","Staff"),("unlinked_admin","Unlinked administrator")], max_length=20)),
                ("activated_at", models.DateTimeField(blank=True, null=True)),
                ("email_verified_at", models.DateTimeField(blank=True, null=True)),
                ("mfa_required", models.BooleanField(default=False)),
                ("school", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to="schools.school")),
            ],
            options={"db_table":"users", "constraints":[
                models.UniqueConstraint(Lower("username"), "school", name="users_school_username_ci_uniq"),
                models.CheckConstraint(condition=models.Q(("is_active",False),("activated_at__isnull",False),_connector="OR"), name="users_active_requires_activation"),
                models.CheckConstraint(condition=models.Q(user_type__in=["student","staff","unlinked_admin"]), name="users_valid_identity"),
            ]},
        ),
    ]
