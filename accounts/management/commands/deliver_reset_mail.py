from django.core.management.base import BaseCommand

from accounts.delivery import verify_channel
from accounts.reset_delivery import dispatch_one


class Command(BaseCommand):
    help = "Process at most 50 queued password reset notifications for the deployed school."

    def handle(self, **options):
        verify_channel()
        count = 0
        while count < 50 and dispatch_one():
            count += 1
        self.stdout.write(f"Processed {count} delivery attempts.")
