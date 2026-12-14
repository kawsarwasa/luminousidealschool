# Luminous Ideal School

A Django modular monolith for one institution. The approved development sequence is in `docs/master/School_Management_Master_Plan.md`; the current layout is in `docs/master/ARCHITECTURE_V1.1_ROOT_LAYOUT.md`.

## Development

Use Python 3.13 and PostgreSQL 16. Create an isolated database and a database user with access to it. Create a virtual environment, install `pip install -r requirements.txt`, and export the variables listed in `.env.example`. Generate the local secret with `python -c "import secrets; print(secrets.token_urlsafe(64))"`. Keep real credentials out of Git.

Set `DJANGO_DEBUG=1` for local development. Run:

```sh
python manage.py check
python manage.py migrate
python manage.py test tests
python manage.py runserver
```

The Bengali homepage is at `/` and the English version at `/en/`. Both show publication empty states. `/health/` reports process liveness. Protected reference files stay at the repository root. Backoffice pages inherit `templates/backoffice/base.html` and require their owning module's authorization before routing. The operator sign-in at `/login/` uses its own reviewed, school-scoped MFA and session checks. Generic Django authentication remains disabled. The office at `/office/` requires explicit provisioned access. See the [Phase 02 deployment guide](docs/progress/PHASE_02_OPERATORS.md).

## Foundation verification

The pull request workflow checks PostgreSQL migrations and tests, compares desktop/mobile branding and navigation against the protected sources, and renders a Bengali exercise containing a superscript and a fraction. The `foundation-rendering` CI artifact includes browser screenshots, a PDF and an editable DOCX with its office-rendered PDF. The document proof uses synthetic text and has no public route. See `docs/progress/DEVELOPMENT_PROGRESS.md` for verified checkpoints.


## School identity preflight

Before configuring a new institution, validate a private JSON file with `python manage.py check_school_identity profile.json`. Supply `name_bn` and `address`; optional fields are `name_en`, `eiin` (string), `board` (verified board UUID), `established_year`, `phone` and `email`. Add `--require-english`, `--require-eiin` or `--require-board` when applicable. This checks the candidate without saving or publishing it. Keep institutional input files outside the repository. The migration stops on conflicting legacy records and requires an authorized data correction before retry.


## Authentication configuration

Protected authentication services resolve the deployment school from `LUMINOUS_SCHOOL_ID`. They do not select the first school in the database. To verify enrolled TOTP credentials, provision a dedicated Fernet key via your secret store in `LUMINOUS_MFA_KEYS`. Set the newest key first and separate retained decryption keys with commas. A key must be retained while it protects existing credentials. Do not store keys, enrollment seeds or one-time codes in Git or logs. A valid password or TOTP check alone does not grant access to any portal.


## Permission registry review

Run `python manage.py check_permission_registry` to reconcile master actions, grantable permissions, public/internal paths and approval workflow references. The command performs no database writes. The independently reviewed classification and institutional policy are prerequisites to seeding permissions and making role-based portal access available.
