from django.contrib.auth.backends import BaseBackend

class DisabledUntilApprovalBackend(BaseBackend):
    """Deny all authentication until the scoped activation/MFA service exists."""
    def authenticate(self, request, **credentials):
        return None

    def get_user(self, user_id):
        return None
