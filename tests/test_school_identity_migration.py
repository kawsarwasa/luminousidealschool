from django.db import connection
from django.db.migrations.executor import MigrationExecutor
from django.test import TransactionTestCase


class SchoolIdentityMigrationTests(TransactionTestCase):
    before = [("schools", "0001_initial")]
    after = [("schools", "0002_school_identity")]

    def test_upgrade_preserves_school_rows_and_blocks_duplicate_eiin(self):
        executor = MigrationExecutor(connection)
        leaves = executor.loader.graph.leaf_nodes()
        executor.migrate(self.before)
        School = executor.loader.project_state(self.before).apps.get_model("schools", "School")
        first = School.objects.create(name_bn="প্রথম", address="ঠিকানা", eiin="00001")
        other = School.objects.create(name_bn="দ্বিতীয়", address="ঠিকানা", eiin="00001")
        try:
            with self.assertRaisesRegex(RuntimeError, "identity preflight"):
                MigrationExecutor(connection).migrate(self.after)
            self.assertEqual(School.objects.filter(eiin="00001").count(), 2)
        finally:
            # This correction applies only to the isolated test fixture.
            School.objects.filter(pk=other.pk).update(eiin=None)
            MigrationExecutor(connection).migrate(leaves)
        School = MigrationExecutor(connection).loader.project_state(self.after).apps.get_model("schools", "School")
        self.assertEqual(School.objects.get(pk=first.pk).eiin, "00001")
        self.assertIsNone(School.objects.get(pk=other.pk).board_id)
