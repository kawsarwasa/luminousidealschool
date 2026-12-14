from django.db import migrations


def links(apps):
    for app in ("staff","hr","students"):
        for owner in apps.get_app_config(app).get_models():
            for field in owner._meta.fields:
                if field.is_relation and field.name != "school":
                    yield owner._meta.db_table, field.column, field.related_model._meta.db_table


def add(apps, editor):
    if editor.connection.vendor != "postgresql":
        return
    for table, column, parent in links(apps):
        editor.execute(f"ALTER TABLE {table} ADD CONSTRAINT tenant_{column} FOREIGN KEY "
                       f"(school_id,{column}) REFERENCES {parent}(school_id,id)")
    for table in ("student_operation_receipts", "student_roll_reservations", "leave_decisions"):
        editor.execute(f"CREATE TRIGGER immutable BEFORE UPDATE OR DELETE ON {table} "
                       "FOR EACH ROW EXECUTE FUNCTION reject_history_change()")
    editor.execute("""
        ALTER TABLE class_sections ADD CONSTRAINT placement_year_target UNIQUE(id,academic_year_id);
        ALTER TABLE student_enrollments ADD CONSTRAINT placement_year_match
          FOREIGN KEY(class_section_id,academic_year_id) REFERENCES class_sections(id,academic_year_id);
        ALTER TABLE student_roll_reservations ADD CONSTRAINT owned_roll UNIQUE(class_section_id,student_id,roll_no);
        ALTER TABLE student_enrollments ADD CONSTRAINT matching_reservation FOREIGN KEY(class_section_id,student_id,roll_no)
          REFERENCES student_roll_reservations(class_section_id,student_id,roll_no);
        ALTER TABLE leave_entitlements ADD CONSTRAINT entitlement_identity UNIQUE(id,staff_id,leave_type_id);
        ALTER TABLE leave_applications ADD CONSTRAINT leave_identity FOREIGN KEY(entitlement_id,staff_id,leave_type_id)
          REFERENCES leave_entitlements(id,staff_id,leave_type_id);
        CREATE FUNCTION people_check_academic_pair() RETURNS trigger LANGUAGE plpgsql AS $$
        DECLARE place_id uuid;
        BEGIN
          IF TG_TABLE_NAME='student_subjects' THEN
            SELECT class_section_id INTO place_id FROM student_enrollments WHERE id=NEW.enrollment_id;
          ELSE
            place_id := NEW.class_section_id;
          END IF;
          IF NOT EXISTS(SELECT 1 FROM class_sections c JOIN class_subjects s
            ON (s.class_id,s.medium_id,s.academic_year_id)=(c.class_id,c.medium_id,c.academic_year_id)
            AND s.group_id IS NOT DISTINCT FROM c.group_id WHERE c.id=place_id AND s.id=NEW.class_subject_id) THEN
            RAISE EXCEPTION 'Mismatched class and subject' USING ERRCODE='23514';
          END IF;
          RETURN NEW;
        END $$;
        CREATE TRIGGER exact_subject BEFORE INSERT OR UPDATE ON student_subjects
          FOR EACH ROW EXECUTE FUNCTION people_check_academic_pair();
        CREATE TRIGGER exact_subject BEFORE INSERT OR UPDATE ON teacher_assignments
          FOR EACH ROW EXECUTE FUNCTION people_check_academic_pair();
    """)


def remove(apps, editor):
    if editor.connection.vendor != "postgresql":
        return
    editor.execute("""
        DROP TRIGGER exact_subject ON student_subjects;
        DROP TRIGGER exact_subject ON teacher_assignments;
        DROP FUNCTION people_check_academic_pair();
        ALTER TABLE leave_applications DROP CONSTRAINT leave_identity;
        ALTER TABLE leave_entitlements DROP CONSTRAINT entitlement_identity;
        ALTER TABLE student_enrollments DROP CONSTRAINT matching_reservation;
        ALTER TABLE student_roll_reservations DROP CONSTRAINT owned_roll;
        ALTER TABLE student_enrollments DROP CONSTRAINT placement_year_match;
        ALTER TABLE class_sections DROP CONSTRAINT placement_year_target;
    """)
    for table in ("student_operation_receipts", "student_roll_reservations", "leave_decisions"):
        editor.execute(f"DROP TRIGGER immutable ON {table}")
    for table, column, parent in links(apps):
        editor.execute(f"ALTER TABLE {table} DROP CONSTRAINT tenant_{column}")


class Migration(migrations.Migration):
    dependencies = [("students","0001_initial"), ("staff","0001_initial"), ("hr","0002_initial"),
                    ("academics","0002_relationships")]
    operations = [migrations.RunPython(add, remove)]
