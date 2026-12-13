from django.core.exceptions import ValidationError
from django.utils.translation import gettext as _


class PasswordLengthValidator:
    def validate(self, password, user=None):
        if not 15 <= len(password) <= 128:
            raise ValidationError(self.get_help_text(), code="password_length")

    def get_help_text(self):
        return _("Use between 15 and 128 characters.")
