from django.db import migrations

# Historical migration state only. Include academic foreign keys crossing app boundaries.
def links(apps):
    owners = [*apps.get_app_config("academics").get_models(), *apps.get_app_config("curriculum").get_models(),
              apps.get_model("schools", "PeriodSetting"), apps.get_model("accounts", "GrantScope")]
    for owner in owners:
        for field in owner._meta.fields:
            if not field.many_to_one or field.name in ("school", "role_permission", "user_role"):
                continue
            yield owner._meta.db_table, field.column, field.related_model._meta.db_table


def add(apps, editor):
    if editor.connection.vendor != "postgresql":
        return
    for table, column, parent in links(apps):
        editor.execute(f"ALTER TABLE {table} ADD CONSTRAINT tenant_{column} FOREIGN KEY "
                       f"(school_id,{column}) REFERENCES {parent}(school_id,id)")
    for target, column in (("user_roles", "user_role_id"), ("role_permissions", "role_permission_id")):
        editor.execute(f"ALTER TABLE {target} ADD CONSTRAINT {target}_scope_target UNIQUE(school_id,role_id,id)")
        editor.execute(f"ALTER TABLE user_grant_scopes ADD CONSTRAINT scope_{target} "
                       f"FOREIGN KEY(school_id,role_id,{column}) REFERENCES {target}(school_id,role_id,id)")
    editor.execute("""
        CREATE FUNCTION check_scope_tuple() RETURNS trigger LANGUAGE plpgsql AS $$
        DECLARE kind text;
        BEGIN
          SELECT p.scope_kind INTO kind FROM role_permissions r JOIN permissions p ON p.id=r.permission_id
            WHERE r.id=NEW.role_permission_id;
          IF NEW.class_subject_id IS NULL AND kind='class_section' THEN RETURN NEW; END IF;
          IF kind='class_subject' AND EXISTS (
            SELECT 1 FROM class_sections c JOIN class_subjects s
            ON (c.academic_year_id,c.class_id,c.medium_id)=(s.academic_year_id,s.class_id,s.medium_id)
            AND c.group_id IS NOT DISTINCT FROM s.group_id
            WHERE c.id=NEW.class_section_id AND s.id=NEW.class_subject_id
          ) THEN RETURN NEW; END IF;
          RAISE EXCEPTION 'Incompatible academic permission' USING ERRCODE='23514';
        END $$;
        CREATE TRIGGER check_academic_scope BEFORE INSERT OR UPDATE ON user_grant_scopes
          FOR EACH ROW EXECUTE FUNCTION check_scope_tuple();
        CREATE VIEW user_class_scopes AS SELECT DISTINCT g.school_id,r.user_id,g.class_section_id
          FROM user_grant_scopes g JOIN user_roles r ON r.id=g.user_role_id;
        CREATE VIEW user_subject_scopes AS SELECT DISTINCT g.school_id,r.user_id,s.subject_id
          FROM user_grant_scopes g JOIN user_roles r ON r.id=g.user_role_id
          JOIN class_subjects s ON s.id=g.class_subject_id;
        CREATE TRIGGER immutable BEFORE UPDATE OR DELETE ON curriculum_syllabus_reviews
          FOR EACH ROW EXECUTE FUNCTION reject_history_change();
        ALTER TABLE period_settings ADD CONSTRAINT ends_same_day CHECK (
          EXTRACT(EPOCH FROM start_time) + 60::bigint * (period_count::bigint * duration_minutes
          + COALESCE(break_duration,0)) < 86400);
    """)


def remove(apps, editor):
    if editor.connection.vendor != "postgresql":
        return
    editor.execute("DROP VIEW user_class_scopes, user_subject_scopes")
    editor.execute("DROP TRIGGER immutable ON curriculum_syllabus_reviews")
    editor.execute("DROP TRIGGER check_academic_scope ON user_grant_scopes")
    editor.execute("DROP FUNCTION check_scope_tuple()")
    editor.execute("ALTER TABLE period_settings DROP CONSTRAINT ends_same_day")
    for target in ("user_roles", "role_permissions"):
        editor.execute(f"ALTER TABLE user_grant_scopes DROP CONSTRAINT scope_{target}")
        editor.execute(f"ALTER TABLE {target} DROP CONSTRAINT {target}_scope_target")
    for table, column, parent in links(apps):
        editor.execute(f"ALTER TABLE {table} DROP CONSTRAINT tenant_{column}")


class Migration(migrations.Migration):
    dependencies = [("academics", "0001_initial"), ("curriculum", "0001_initial"),
                    ("accounts", "0007_grantscope"), ("schools", "0008_periodsetting")]
    operations = [migrations.RunPython(add, remove)]
