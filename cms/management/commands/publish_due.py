from django.core.management.base import BaseCommand
from django.utils import timezone
from cms.models import Schedule
from cms.services import run_schedule
from schools.context import deployed_school


class Command(BaseCommand):
    help = "Release due CMS versions after rechecking the publisher's current permissions."

    def handle(self, **options):
        jobs = list(Schedule.objects.filter(school=deployed_school(), execution_status="pending",
            scheduled_at__lte=timezone.now()).order_by("scheduled_at").values_list("id",flat=True)[:100])
        self.stdout.write(f"Released {sum(run_schedule(pk) for pk in jobs)} of {len(jobs)} due versions.")
