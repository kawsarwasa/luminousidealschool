from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone
from datetime import timedelta

from accounts.delivery import deliver, verify_channel
from accounts.models import PasswordResetToken, User
from accounts.recovery import send_private_token
from schools.context import deployed_school


class Command(BaseCommand):
    help = "Reissue an activation code for a pending, verified deployment invitation."

    def add_arguments(self, parser):
        parser.add_argument("username")

    def handle(self, username, **options):
        verify_channel()
        user = User.objects.filter(school=deployed_school(), username__iexact=username,
                                   is_active=False, activated_at=None, email_verified_at__isnull=False).first()
        if not user or not PasswordResetToken.objects.filter(user=user, purpose="activate").exists():
            raise CommandError("No pending invitation.")
        if PasswordResetToken.objects.filter(user=user, created_at__gt=timezone.now()-timedelta(minutes=15)).exists():
            raise CommandError("Wait for the invitation cooldown.")
        send_private_token(user_id=user.pk, purpose="activate", deliver=deliver)
        self.stdout.write("Invitation queued for the existing verified address.")
