from django.db import migrations


def links(apps):
    for owner in apps.get_app_config("admissions").get_models():
        for field in owner._meta.fields:
            if field.is_relation and field.name != "school":
                yield owner._meta.db_table, field.column, field.related_model._meta.db_table


HISTORY = ("admission_decisions", "admission_reviews", "admission_placement_plans",
           "admission_application_profiles", "admission_application_guardians")


def forward(apps, editor):
    if editor.connection.vendor != "postgresql":
        return
    for table, column, target in links(apps):
        editor.execute(f"ALTER TABLE {table} ADD CONSTRAINT tenant_{column} FOREIGN KEY "
                       f"(school_id,{column}) REFERENCES {target}(school_id,id)")
    for table in HISTORY:
        editor.execute(f"CREATE TRIGGER immutable BEFORE UPDATE OR DELETE ON {table} "
                       "FOR EACH ROW EXECUTE FUNCTION reject_history_change()")
    editor.execute("""
        ALTER TABLE admission_placement_plans ADD CONSTRAINT plan_revision
            UNIQUE(id,application_id,reviewed_revision,class_section_id);
        ALTER TABLE admission_applications ADD CONSTRAINT application_session UNIQUE(id,session_id);
        ALTER TABLE admission_seat_reservations ADD CONSTRAINT hold_session
            FOREIGN KEY(application_id,session_id) REFERENCES admission_applications(id,session_id),
            ADD CONSTRAINT hold_plan FOREIGN KEY(placement_plan_id,application_id,reviewed_revision,class_section_id)
            REFERENCES admission_placement_plans(id,application_id,reviewed_revision,class_section_id),
            ADD CONSTRAINT hold_quota FOREIGN KEY(session_id,class_section_id)
            REFERENCES admission_class_capacity(session_id,class_section_id);
        ALTER TABLE student_enrollments ADD CONSTRAINT enrolled_student UNIQUE(id,student_id);
        ALTER TABLE admission_enrollments ADD CONSTRAINT confirmed_student
            FOREIGN KEY(enrollment_id,student_id) REFERENCES student_enrollments(id,student_id);
    """)


def backward(apps, editor):
    if editor.connection.vendor != "postgresql":
        return
    editor.execute("""
        ALTER TABLE admission_enrollments DROP CONSTRAINT confirmed_student;
        ALTER TABLE student_enrollments DROP CONSTRAINT enrolled_student;
        ALTER TABLE admission_seat_reservations DROP CONSTRAINT hold_session, DROP CONSTRAINT hold_plan,
            DROP CONSTRAINT hold_quota;
        ALTER TABLE admission_applications DROP CONSTRAINT application_session;
        ALTER TABLE admission_placement_plans DROP CONSTRAINT plan_revision;
    """)
    for table in HISTORY:
        editor.execute(f"DROP TRIGGER immutable ON {table}")
    for table, column, target in links(apps):
        editor.execute(f"ALTER TABLE {table} DROP CONSTRAINT tenant_{column}")


class Migration(migrations.Migration):
    dependencies = [("admissions", "0001_initial")]
    operations = [migrations.RunPython(forward, backward)]
