# School office development checkpoint · 14 December 2026

These are development features for a single school. The demo requires no institutional permission report. A live operator still requires the reviewed G06-02 decisions and the separate provisioning procedure in [operator setup](PHASE_02_OPERATORS.md). The school has not supplied those artifacts. The demo is isolated. Public intake in school deployments requires explicit setup.

## Windows quick start

From PowerShell in the repository root use `.\start-demo.cmd`. Python 3.13 and PostgreSQL 16 with command-line tools are required. The script looks for the PostgreSQL bin folder on PATH or in the usual Program Files installation. It uses port 8010, a new temporary cluster and a generated database password. It requires no school database password, administrator account or changes to the existing PostgreSQL service. After the terminal prints the generated passwords, open [the demo](http://127.0.0.1:8010/), use the top login link and enter the current password for `demo`. No authenticator is needed. To update an older running demo, stop it with Ctrl+C before restarting. This discards its temporary records. The launcher never creates accounts on a school database.

To verify the temporary cluster without starting the web server, run `python demo.py --temporary --check` after installing dependencies. Running `python manage.py runserver` uses your ordinary configured database and creates no users. The demo sign-in belongs to the temporary server.

## Alternative using a local development server

Use a Python 3.13 virtual environment with the repository requirements and a dedicated local PostgreSQL 16 development server. Its role needs access to the postgres maintenance database and permission to create a temporary database. Keep the ordinary application role separate. The launcher reads POSTGRES_USER, POSTGRES_PASSWORD and POSTGRES_PORT. The host must be loopback. The default port is 5432.

PowerShell example from the repository root, with PostgreSQL already running and the virtual environment activated. Use your local development role when prompted.

```powershell
python -m pip install -r requirements.txt
$env:POSTGRES_USER = Read-Host "Local PostgreSQL development role"
$credential = Get-Credential -UserName $env:POSTGRES_USER -Message "Local PostgreSQL password"
$env:POSTGRES_PASSWORD = $credential.GetNetworkCredential().Password
try {
    python demo.py --check
    if ($LASTEXITCODE -eq 0) { python demo.py }
} finally {
    Remove-Item Env:POSTGRES_PASSWORD
    Remove-Variable credential
}
```

Open [the local login page](http://127.0.0.1:8000/login/) with the server running. If that port is busy use `python demo.py --port 8010` and the URL shown in the terminal. The check logs both accounts in through CSRF-protected forms, checks password-only session isolation and exercises the office routes in a separate temporary database.

- Use only synthetic data. Each launch creates a fresh random database, local policy file, MFA keys, demo credentials and initial class data. Email stays in memory.
- Sign in as demo using the password printed in the terminal. Open a private window for reviewer with the other generated password. For an optional authenticator test, run `python demo.py --temporary --with-mfa --check`. Only disposable demo users can sign in with a password alone. Keep the terminal and enrollment keys private.
- Use Ctrl+C for normal shutdown. The temporary database is dropped on exit. A machine crash can leave a temporary database behind. No school data is needed for the exercise.
- The two demo users have broad synthetic school-level actions for the development screens only. The registry digest and real approval file are never replaced in a running school installation.

## Exercises

1. Open **একাডেমিক কাঠামো**. Check the six seeded classes, section, shift, medium, two compulsory subjects and capacity. Add a subject and associate it with the active class. Preview annual mapping into the draft year. It copies the applicable academic combinations only.
2. Use **শিক্ষাক্রম ও সিলেবাস** for curriculum versions, subject structure, chapters, topics, syllabus selection and review. Switch to the second operator for independent decisions. Published records retain their version.
3. In **শিক্ষক ও কর্মচারী**, create a department, employment type and role-specific designation before registering staff. For a teacher choose a medium and record subject expertise before assigning a compatible class and subject. Add qualifications, set positive daily and weekly period limits, and record non-overlapping availability on a configured working day. Missing availability carries no assumption of eligibility. Check an entitlement and submit a leave request for another operator to decide.
4. In **শিক্ষার্থী**, enter a synthetic student, date of birth, approved gender and relationship, primary contact and active class. Leave roll empty for automatic allocation. Open the student code to see authorized details. The demo enables direct registration separately. Deployment defaults keep it disabled.
5. In **ভর্তি**, create a session covering today in the active year. Assign a quota to a section and open the session. Create and submit a manual application with a distinct synthetic identity. In the reviewer's window, open the application, begin review and record a sample evidence reference after checking the data. Approve or reject separately. Approval holds a seat. Confirm enrollment as an authorized operator. A new student is created only upon confirmation. Check the student list and remaining seats.
6. To correct the planned roll or move processing to another day, return the reviewed application with a reason, then have the preparer create a new revision. This releases the original hold. Review and approval must be repeated. Closing a session stops new submissions. Finalization waits for all unresolved applications and live holds.

### Admission status summary

Open **ভর্তি প্রতিবেদন** under a session. Pick office or online submissions, an optional class and status, and an optional submission date range. Leaving dates empty includes drafts. The summary separates applications from completed, unreversed enrollments. Preview again after any change. An authorized operator can download the same counts as a Bengali CSV within five minutes of the preview and recent login verification. School operators verify MFA at sign-in. The summary omits applicant names, application numbers, contacts and tracking credentials.

## Dashboard, publishing and online intake

- Sign in at the top of the public homepage or visit `/dashboard.html`. The dashboard uses live source counts, permissions and current school context. The student search accepts a name or code. Its year selection applies to academic and admission data. Staff, upcoming holidays, notices and activity show current information. A student registered directly is distinct from a newly confirmed admission.
- Open **ওয়েবসাইট প্রকাশনা** and save a draft. A different authorized publisher can preview it and publish immediately or schedule a release. Older published content remains visible until replacement. Set expiry in Dhaka time. Run `python manage.py publish_due` regularly in the same deployment for scheduled publications. The command rechecks authority and processes up to 100 due items per run. Expired items disappear at read time.
- Open **ভর্তির আবেদন** in the demo. Choose the sample session and enter fictional data. Save the one-time secret separately from the ADM number. Tracking at `/admission/track/` requires both on each lookup. The server retains a keyed digest. A retry of an identical submission returns the reference without reissuing the secret. The mobile form has no file fields.
- Under **ভর্তি**, open the online application and propose a placement and roll. A second operator begins review, records verification and approves. Confirm enrollment and check the changed dashboard totals and tracking status.
- Live intake is disabled without the deployment's own ONLINE_ADMISSION configuration. It must identify approved session UUIDs mapped to true, the published admission declaration slug, explicit submit and lookup rates per minute and a credential lifetime in hours. Only document-free applications are supported. The disposable demo demonstrates the exact keys. Never reuse demo policy or sample terms for a school.

## Coverage and remaining work

| Roadmap | Working paths | Remaining scope |
|---|---|---|
| 02 | Existing restricted operators, academic references, settings and MFA | Institutional review, live provisioning, scoped staff and student account flows, recovery, delegation, approved media, templates and signatories |
| 03 | School-scoped academic masters, annual mapping, period and break defaults, curriculum and syllabus versions with review | Complete grade mappings and dependency checks, lifecycle changes, downstream publication and exports |
| 04 | Staff, initial appointments, qualifications, availability, workload limits, subject expertise, assignments, leave, student and guardian registration, roll ownership and subject assignment | Private document workflows, broader HR and placement history, duplicate resolution, linked accounts, bulk import, authorized reports and exports |
| 05 | Manual and public intake, private tracking, quota and capacity, snapshot, independent review, corrections, reservation, conversion, retry, finalization and status summary CSV | Credential recovery, public correction, selection import, controlled uploads and verification, existing-student resolution, full correction and reversal, account provisioning, issued documents and detailed registers |
| 06 | Restored bilingual home design, pages, notices, FAQs, testimonials, event highlights, contact information, facilities, versioned preview, scheduling and withdrawal | Media, downloads, menus, section configuration, public directories and full editorial workflows |
| 07–16 | Live admin overview, calendar, admissions and student statistics, foundation rendering proof | Routine, question bank, question papers, examinations, results, printable ID cards, portals, remaining dashboard reports, promotion and release verification |

The demo uses sample school choices for gender, relationship, working days, manual review and a 24-hour hold. These are demonstration inputs. School policy must supply the real choices. The manual exercise records a reviewer's evidence reference. It does not upload or certify a document. New operator screens are school-wide and require the corresponding current grants. Narrow grants must never be widened to gain access.

The main verification commands are `python manage.py check_permission_registry`, `python manage.py makemigrations --check --dry-run`, `python manage.py migrate --noinput`, `python manage.py test tests` and `python demo.py --check`. Run these only on isolated development infrastructure. The school-wide username uniqueness warning auth.W004 is expected with the school-aware authentication flow. The full suite includes a reversible migration exercise and a two-operator last-seat test. CI also compares the protected layouts and checks browser and office document output. The repository Actions history records the test results for each merged change.
