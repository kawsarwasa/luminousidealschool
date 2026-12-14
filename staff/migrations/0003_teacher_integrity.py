from django.db import migrations


def tenant_keys(apps, editor, remove=False):
    if editor.connection.vendor != "postgresql":
        return
    for name in ("Availability", "Qualification", "Workload"):
        model = apps.get_model("staff", name)
        for field in model._meta.fields:
            if not field.is_relation or field.name == "school":
                continue
            statement = f"ALTER TABLE {model._meta.db_table} "
            if remove:
                statement += f"DROP CONSTRAINT tenant_{field.column}"
            else:
                statement += (f"ADD CONSTRAINT tenant_{field.column} FOREIGN KEY (school_id,{field.column}) "
                              f"REFERENCES {field.related_model._meta.db_table}(school_id,id)")
            editor.execute(statement)


def reverse(apps, editor):
    tenant_keys(apps, editor, remove=True)


class Migration(migrations.Migration):
    dependencies = [("staff", "0002_availability_qualification_workload")]
    operations = [migrations.RunPython(tenant_keys, reverse)]
