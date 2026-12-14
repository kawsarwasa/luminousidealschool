import json

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from accounts.registry_review import review_registry
from accounts.review import source_digest


class Command(BaseCommand):
    help = "Check the source permission registry for structural consistency before independent review."

    def handle(self, **options):
        directory = settings.BASE_DIR / "docs/master/permissions/STEP_00.07_R1"
        try:
            report = review_registry(directory)
            report["source_digest"] = source_digest(directory)
        except (OSError, ValueError, KeyError) as exc:
            raise CommandError(str(exc)) from exc
        self.stdout.write(json.dumps(report, indent=2))
