from django.db import migrations


def add(apps, editor):
    if editor.connection.vendor != "postgresql":
        return
    for table in ["school_holidays", "working_days"]:
        editor.execute(f"ALTER TABLE {table} ADD CONSTRAINT within_school "
                       "FOREIGN KEY (school_id,academic_year_id) REFERENCES academic_years(school_id,id)")
    editor.execute("ALTER TABLE school_settings ADD CONSTRAINT within_school "
                   "FOREIGN KEY (school_id,default_medium_id) REFERENCES school_mediums(school_id,id)")
    editor.execute("ALTER TABLE document_templates ADD CONSTRAINT within_school FOREIGN KEY "
                   "(school_id,family_id,document_type) REFERENCES document_template_families(school_id,id,document_type)")
    editor.execute("""
        CREATE FUNCTION check_school_calendar() RETURNS trigger LANGUAGE plpgsql AS $$
        BEGIN
            IF TG_TABLE_NAME = 'school_holidays' THEN
                PERFORM 1 FROM academic_years WHERE id=NEW.academic_year_id AND school_id=NEW.school_id
                    AND start_date<=NEW.start_date AND end_date>=NEW.end_date FOR UPDATE;
                IF NOT FOUND THEN RAISE EXCEPTION 'Holiday outside year' USING ERRCODE='23514'; END IF;
            ELSIF TG_TABLE_NAME = 'academic_years' THEN
                IF EXISTS (SELECT 1 FROM school_holidays WHERE academic_year_id=NEW.id AND
                           (start_date<NEW.start_date OR end_date>NEW.end_date)) THEN
                    RAISE EXCEPTION 'Year would exclude a holiday' USING ERRCODE='23514';
                END IF;
            ELSIF TG_TABLE_NAME = 'school_settings' THEN
                IF NEW.default_medium_id IS NOT NULL THEN
                    PERFORM 1 FROM school_mediums WHERE id=NEW.default_medium_id AND is_enabled FOR UPDATE;
                    IF NOT FOUND THEN RAISE EXCEPTION 'Disabled medium' USING ERRCODE='23514'; END IF;
                END IF;
            ELSIF TG_TABLE_NAME = 'school_mediums' THEN
                IF NOT NEW.is_enabled AND EXISTS (SELECT 1 FROM school_settings WHERE default_medium_id=NEW.id)
                THEN RAISE EXCEPTION 'Default medium in use' USING ERRCODE='23514'; END IF;
            END IF;
            RETURN NEW;
        END
        $$
    """)
    for table in ["school_holidays", "academic_years", "school_settings", "school_mediums"]:
        editor.execute(f"CREATE TRIGGER valid_calendar BEFORE INSERT OR UPDATE ON {table} "
                       "FOR EACH ROW EXECUTE FUNCTION check_school_calendar()")


def remove(apps, editor):
    if editor.connection.vendor != "postgresql":
        return
    for table in ["school_holidays", "academic_years", "school_settings", "school_mediums"]:
        editor.execute(f"DROP TRIGGER valid_calendar ON {table}")
    editor.execute("DROP FUNCTION check_school_calendar()")
    for table in ["school_holidays", "working_days", "school_settings", "document_templates"]:
        editor.execute(f"ALTER TABLE {table} DROP CONSTRAINT within_school")


class Migration(migrations.Migration):
    dependencies = [("schools", "0004_academic_settings")]
    operations = [migrations.RunPython(add, remove)]
