from django.db import migrations


def add(apps, editor):
    if editor.connection.vendor == "postgresql":
        editor.execute("ALTER TABLE event_deliveries ADD CONSTRAINT delivery_tenant "
                       "FOREIGN KEY (school_id,event_id) REFERENCES event_outbox(school_id,id)")


def remove(apps, editor):
    if editor.connection.vendor == "postgresql":
        editor.execute("ALTER TABLE event_deliveries DROP CONSTRAINT delivery_tenant")


class Migration(migrations.Migration):
    dependencies = [("schools", "0006_delivery")]
    operations = [migrations.RunPython(add, remove)]
