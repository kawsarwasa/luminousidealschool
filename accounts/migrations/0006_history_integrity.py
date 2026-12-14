from django.db import migrations


LINKS = (
    ("configuration_change_requests", "submitted_by", "users"),
    ("configuration_change_requests", "approved_by", "users"),
    ("configuration_change_requests", "base_version_id", "configuration_versions"),
    ("configuration_versions", "approved_by", "users"),
    ("configuration_versions", "change_request_id", "configuration_change_requests"),
    ("configuration_change_actions", "change_request_id", "configuration_change_requests"),
    ("configuration_change_actions", "actor_id", "users"),
    ("event_outbox", "actor_id", "users"),
    ("critical_events", "actor_id", "users"),
    ("password_reset_tokens", "user_id", "users"),
    ("user_sessions", "user_id", "users"),
)
HISTORY = ("critical_events", "configuration_change_actions", "configuration_versions", "event_outbox")


def install(apps, editor):
    if editor.connection.vendor != "postgresql":
        return
    for table, column, target in LINKS:
        editor.execute(f"ALTER TABLE {table} ADD CONSTRAINT {table}_{column}_tenant "
                       f"FOREIGN KEY (school_id, {column}) REFERENCES {target} (school_id, id)")
    editor.execute("ALTER TABLE mfa_credentials ADD CONSTRAINT credential_identity UNIQUE (school_id,user_id,id)")
    editor.execute("ALTER TABLE user_sessions ADD CONSTRAINT session_factor_owner FOREIGN KEY "
                   "(school_id,user_id,mfa_credential_id) REFERENCES mfa_credentials (school_id,user_id,id)")
    editor.execute("""
        CREATE FUNCTION reject_history_change() RETURNS trigger LANGUAGE plpgsql AS $$
        BEGIN
            RAISE EXCEPTION 'History is append-only' USING ERRCODE = '23514';
        END
        $$
    """)
    for table in HISTORY:
        editor.execute(f"CREATE TRIGGER immutable BEFORE UPDATE OR DELETE ON {table} "
                       "FOR EACH ROW EXECUTE FUNCTION reject_history_change()")


def remove(apps, editor):
    if editor.connection.vendor != "postgresql":
        return
    for table in HISTORY:
        editor.execute(f"DROP TRIGGER immutable ON {table}")
    editor.execute("DROP FUNCTION reject_history_change()")
    editor.execute("ALTER TABLE user_sessions DROP CONSTRAINT session_factor_owner")
    editor.execute("ALTER TABLE mfa_credentials DROP CONSTRAINT credential_identity")
    for table, column, target in LINKS:
        editor.execute(f"ALTER TABLE {table} DROP CONSTRAINT {table}_{column}_tenant")


class Migration(migrations.Migration):
    dependencies = [("accounts", "0005_session_and_recovery")]
    operations = [migrations.RunPython(install, remove)]
