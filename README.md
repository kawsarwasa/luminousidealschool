# Luminous Ideal School

A Django modular monolith for one institution. The approved development sequence is in `docs/master/School_Management_Master_Plan.md`; the current layout is in `docs/master/ARCHITECTURE_V1.1_ROOT_LAYOUT.md`.

## Try the school office locally

On Windows, install Python 3.13 and the PostgreSQL 16 command-line tools. Run **start-demo.cmd** from the repository root. The launcher prepares a Python virtual environment, installs pinned requirements, starts a temporary loopback PostgreSQL cluster and prints the two sign-in passwords. Keep the terminal open and visit [the demo homepage](http://127.0.0.1:8010/).

Use **ড্যাশবোর্ড লগইন** with username `demo` and its current terminal password. The local demo opens the dashboard directly after password verification. No QR or code is needed. Use `reviewer` in a separate private window for independent approval. New launches create fresh credentials. Use only fictional data. Ctrl+C ends the session and clears the demo database.

For other systems with PostgreSQL tools on PATH, install the requirements and run `python demo.py --temporary --port 8010`. A separate [walkthrough](docs/progress/ACADEMICS_AND_ENROLLMENT.md) covers an existing development server and the current roadmap.

## Development

Use Python 3.13 and PostgreSQL 16. Create an isolated database and a database user with access to it. Create a virtual environment, install `pip install -r requirements.txt`, and export the variables listed in `.env.example`. Generate the local secret with `python -c "import secrets; print(secrets.token_urlsafe(64))"`. Keep real credentials out of Git.

Set `DJANGO_DEBUG=1` for local development. Run:

```sh
python manage.py check
python manage.py migrate
python manage.py test tests
python manage.py runserver
```

The Bengali homepage is at `/` and the English version at `/en/`. The English layout is also available at `/index.html`. The top bar and footer link to the protected dashboard. Both `/dashboard/` and `/dashboard.html` redirect visitors to sign-in. Authenticated operators see the dashboard with the appropriate grants or their authorized office menu. `/health/` reports process liveness. Protected reference files stay at the repository root. Backoffice pages inherit `templates/backoffice/base.html` and require their owning module's authorization before routing. The operator sign-in at `/login/` uses its own reviewed, school-scoped MFA and session checks. Generic Django authentication remains disabled. The office at `/office/` requires explicit provisioned access. See the [Phase 02 deployment guide](docs/progress/PHASE_02_OPERATORS.md).

## Foundation verification

The pull request workflow checks PostgreSQL migrations and tests, compares desktop/mobile branding and navigation against the protected sources, and renders a Bengali exercise containing a superscript and a fraction. The `foundation-rendering` CI artifact includes browser screenshots, a PDF and an editable DOCX with its office-rendered PDF. The document proof uses synthetic text and has no public route. See `docs/progress/DEVELOPMENT_PROGRESS.md` for verified checkpoints.


## School identity preflight

Before configuring a new institution, validate a private JSON file with `python manage.py check_school_identity profile.json`. Supply `name_bn` and `address`; optional fields are `name_en`, `eiin` (string), `board` (verified board UUID), `established_year`, `phone` and `email`. Add `--require-english`, `--require-eiin` or `--require-board` when applicable. This checks the candidate without saving or publishing it. Keep institutional input files outside the repository. The migration stops on conflicting legacy records and requires an authorized data correction before retry.


## Authentication configuration

Protected authentication services resolve the deployment school from `LUMINOUS_SCHOOL_ID`. They do not select the first school in the database. To verify enrolled TOTP credentials, provision a dedicated Fernet key via your secret store in `LUMINOUS_MFA_KEYS`. Set the newest key first and separate retained decryption keys with commas. A key must be retained while it protects existing credentials. Do not store keys, enrollment seeds or one-time codes in Git or logs. A valid password or TOTP check alone does not grant access to any portal.


## Permission registry review

Run `python manage.py check_permission_registry` to reconcile master actions, grantable permissions, public/internal paths and approval workflow references. The command performs no database writes. The independently reviewed classification and institutional policy are prerequisites to seeding permissions and making role-based portal access available.

## Alternative demo using an existing PostgreSQL development server

Use a local PostgreSQL 16 development account with CREATEDB and access to the local postgres maintenance database. Configure POSTGRES_USER, POSTGRES_PASSWORD and POSTGRES_PORT in the terminal. Activate the Python environment and install requirements as above. The demo refuses remote databases and creates a **new temporary database** with a random name. It generates its own temporary secret, local MFA keys, test-only registry decisions and two disposable users. No existing school database or real review is needed. SMTP delivery is disabled.

```sh
python demo.py --check
python demo.py
```

Open [the local sign-in](http://127.0.0.1:8000/login/) and use the temporary password printed in the terminal for demo. Open a private window for reviewer to approve a submitted draft. Only the two generated accounts in this disposable local database have password-only access. To test MFA explicitly, run `python demo.py --temporary --with-mfa --port 8010`. Ordinary school logins still require MFA. Do not share terminal output, authenticator seeds or personal information. Each launch issues fresh credentials.

The sample school includes an active year, a draft year, six classes, two subjects, synthetic students and staff, sample notices and an online admission session. In the school office, try academic structure, annual preview, draft curriculum, chapters, review, and syllabus publication. For a curriculum, first create the version, then map a subject and add a chapter before submitting. The separate reviewer can approve it. A syllabus uses approved content. Sample settings have no authority outside this disposable database.

Stop using Ctrl+C. The launcher removes only the database it created in this run on normal exit. An abrupt process kill may leave a database with the luminous_demo_ prefix. Inspect it before manual cleanup. Never use the demo as a deployed service. For institutional setup, use the separate operator guide.
