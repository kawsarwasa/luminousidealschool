import uuid
from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="School",
            fields=[
                ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("name_bn", models.CharField(max_length=200)),
                ("name_en", models.CharField(blank=True, max_length=200, null=True)),
                ("eiin", models.CharField(blank=True, max_length=20, null=True)),
                ("address", models.TextField()),
                ("phone", models.CharField(blank=True, max_length=32, null=True)),
                ("email", models.EmailField(blank=True, max_length=254, null=True)),
                ("established_year", models.PositiveSmallIntegerField(blank=True, null=True)),
            ],
            options={"db_table": "schools"},
        ),
    ]
