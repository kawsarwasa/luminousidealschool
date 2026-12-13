from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.test import SimpleTestCase


class PasswordPolicyTests(SimpleTestCase):
    def test_boundaries_and_unicode_spaces(self):
        for size in (15, 128):
            validate_password(("ঋৎ ক" * 40)[:size])
        for size in (14, 129):
            with self.assertRaises(ValidationError):
                validate_password(("ঋৎ ক" * 40)[:size])
