from django.db import migrations


def forward(apps, editor):
    if editor.connection.vendor == "postgresql":
        editor.execute("""
          ALTER TABLE admission_tracking_tokens ADD CONSTRAINT tracking_school
            FOREIGN KEY (school_id,application_id) REFERENCES admission_applications(school_id,id);
          ALTER TABLE admission_public_submission_evidence ADD CONSTRAINT declaration_school
            FOREIGN KEY (school_id,application_id) REFERENCES admission_applications(school_id,id);
          CREATE TRIGGER immutable BEFORE UPDATE OR DELETE ON admission_public_submission_evidence
            FOR EACH ROW EXECUTE FUNCTION reject_history_change();
        """)


def backward(apps, editor):
    if editor.connection.vendor == "postgresql":
        editor.execute("""
          DROP TRIGGER immutable ON admission_public_submission_evidence;
          ALTER TABLE admission_public_submission_evidence DROP CONSTRAINT declaration_school;
          ALTER TABLE admission_tracking_tokens DROP CONSTRAINT tracking_school;
        """)


class Migration(migrations.Migration):
    dependencies = [("admissions","0003_publicrate_submissionevidence_trackingtoken")]
    operations = [migrations.RunPython(forward,backward)]
