import re

from django import forms

from .models import School


class SchoolIdentityForm(forms.ModelForm):
    """Validate proposed identity fields; applying an effective change is a separate workflow."""

    class Meta:
        model = School
        fields = ("name_bn", "name_en", "eiin", "board", "established_year",
                  "address", "phone", "email")

    def __init__(self, *args, requires_english=False, requires_eiin=False, requires_board=False, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["name_en"].required = requires_english
        self.fields["eiin"].required = requires_eiin
        self.fields["board"].required = requires_board

    def clean_phone(self):
        value = self.cleaned_data["phone"]
        if value:
            digits = re.sub(r"[\s().-]", "", value)
            if not re.fullmatch(r"\+?\d+", digits):
                raise forms.ValidationError("Enter a local or international phone number.")
        return value
