import json
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError

from schools.forms import SchoolIdentityForm


class Command(BaseCommand):
    help = "Validate school identity JSON against the local database before initial setup. Read-only."

    def add_arguments(self, parser):
        parser.add_argument("file", type=Path)
        parser.add_argument("--require-english", action="store_true", help="English publication or documents apply.")
        parser.add_argument("--require-eiin", action="store_true", help="EIIN applies to this institution.")
        parser.add_argument("--require-board", action="store_true", help="Board affiliation applies.")

    def handle(self, file, require_english=False, require_eiin=False, require_board=False, **options):
        try:
            payload = json.loads(file.read_text(encoding="utf-8-sig"))
        except (OSError, UnicodeError, ValueError) as exc:
            raise CommandError("The input must be a readable UTF-8 JSON file.") from exc
        if not isinstance(payload, dict) or set(payload) - set(SchoolIdentityForm.Meta.fields):
            raise CommandError("Use a JSON object containing only school identity fields.")
        if payload.get("eiin") is not None and not isinstance(payload["eiin"], str):
            raise CommandError("Supply EIIN as text to preserve leading zeros.")
        for field, value in payload.items():
            if field == "established_year" and type(value) is int:
                continue
            if value is not None and not isinstance(value, str):
                raise CommandError("Identity fields require text, except the numeric established year.")
        form = SchoolIdentityForm(payload, requires_english=require_english,
                                  requires_eiin=require_eiin, requires_board=require_board)
        if not form.is_valid():
            raise CommandError("Invalid identity fields: " + ", ".join(form.errors))
        self.stdout.write(self.style.SUCCESS("School identity validation passed."))
