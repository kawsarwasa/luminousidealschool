from django.db import migrations


def apply(apps, editor):
    if editor.connection.vendor == "postgresql":
        editor.execute("""
            ALTER TABLE cms_content_items
              ADD CONSTRAINT cms_item_creator FOREIGN KEY (school_id,created_by_id) REFERENCES users(school_id,id),
              ADD CONSTRAINT cms_own_draft FOREIGN KEY (id,draft_version_id) REFERENCES cms_content_versions(content_item_id,id),
              ADD CONSTRAINT cms_own_release FOREIGN KEY (id,published_version_id) REFERENCES cms_content_versions(content_item_id,id);
            ALTER TABLE cms_content_versions
              ADD CONSTRAINT cms_version_editor FOREIGN KEY (school_id,created_by_id) REFERENCES users(school_id,id),
              ADD CONSTRAINT cms_version_item FOREIGN KEY (school_id,content_item_id) REFERENCES cms_content_items(school_id,id);
            ALTER TABLE cms_publication_schedules
              ADD CONSTRAINT cms_schedule_owner FOREIGN KEY (school_id,scheduled_by_id) REFERENCES users(school_id,id),
              ADD CONSTRAINT cms_schedule_item FOREIGN KEY (school_id,content_item_id) REFERENCES cms_content_items(school_id,id),
              ADD CONSTRAINT cms_schedule_version FOREIGN KEY (content_item_id,version_id) REFERENCES cms_content_versions(content_item_id,id);
            CREATE TRIGGER immutable BEFORE DELETE OR UPDATE ON cms_content_versions
              FOR EACH ROW EXECUTE FUNCTION reject_history_change();
        """)


def reverse(apps, editor):
    if editor.connection.vendor == "postgresql":
        editor.execute("""
            DROP TRIGGER immutable ON cms_content_versions;
            ALTER TABLE cms_publication_schedules DROP CONSTRAINT cms_schedule_owner,
              DROP CONSTRAINT cms_schedule_item, DROP CONSTRAINT cms_schedule_version;
            ALTER TABLE cms_content_versions DROP CONSTRAINT cms_version_editor, DROP CONSTRAINT cms_version_item;
            ALTER TABLE cms_content_items DROP CONSTRAINT cms_item_creator,
              DROP CONSTRAINT cms_own_draft, DROP CONSTRAINT cms_own_release;
        """)


class Migration(migrations.Migration):
    dependencies = [("cms","0001_initial"), ("accounts","0006_history_integrity")]
    operations = [migrations.RunPython(apply, reverse)]
