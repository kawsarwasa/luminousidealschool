# School office development checkpoint · 14 December 2026

These are development features for a single school. The demo requires no institutional permission report. A live operator still requires the reviewed G06-02 decisions and the separate provisioning procedure in [operator setup](PHASE_02_OPERATORS.md). The school has not supplied those artifacts. No public intake, actual school users or production permissions are activated here.

## Local demonstration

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

Open [the local login page](http://127.0.0.1:8000/login/) with the server running. If that port is busy use `python demo.py --port 8010` and the URL shown in the terminal. The check logs both accounts in through CSRF-protected forms, verifies authenticator codes and exercises the office routes in a separate temporary database.

- Use only synthetic data. Each launch creates a fresh random database, local policy file, MFA keys, demo credentials and initial class data. Email stays in memory.
- Sign in as demo using the password printed in the terminal. Add the first-login key to an authenticator and enter a current code. Open a private window for reviewer with the other generated password and its own authenticator entry. Keep the terminal and enrollment keys private.
- Use Ctrl+C for normal shutdown. The temporary database is dropped on exit. A machine crash can leave a temporary database behind. No school data is needed for the exercise.
- The two demo users have broad synthetic school-level actions for the development screens only. The registry digest and real approval file are never replaced in a running school installation.

## Exercises

1. Open **একাডেমিক কাঠামো**. Check the seeded class, section, shift, medium, two compulsory subjects and capacity. Add a subject and associate it with the active class. Preview annual mapping into the draft year. It copies the applicable academic combinations only.
2. Use **শিক্ষাক্রম ও সিলেবাস** for curriculum versions, subject structure, chapters, topics, syllabus selection and review. Switch to the second operator for independent decisions. Published records retain their version.
3. In **শিক্ষক ও কর্মচারী**, create a department, employment type and role-specific designation before registering staff. For a teacher choose a medium and record subject expertise before assigning a compatible class and subject. Add qualifications, set positive daily and weekly period limits, and record non-overlapping availability on a configured working day. Missing availability carries no assumption of eligibility. Check an entitlement and submit a leave request for another operator to decide.
4. In **শিক্ষার্থী**, enter a synthetic student, date of birth, approved gender and relationship, primary contact and active class. Leave roll empty for automatic allocation. Open the student code to see authorized details. The demo enables direct registration separately. Deployment defaults keep it disabled.
5. In **ভর্তি**, create a session covering today in the active year. Assign a quota to a section and open the session. Create and submit a manual application with a distinct synthetic identity. In the reviewer's window, open the application, begin review and record a sample evidence reference after checking the data. Approve or reject separately. Approval holds a seat. Confirm enrollment as an authorized operator. A new student is created only upon confirmation. Check the student list and remaining seats.
6. To correct the planned roll or move processing to another day, return the reviewed application with a reason, then have the preparer create a new revision. This releases the original hold. Review and approval must be repeated. Closing a session stops new submissions. Finalization waits for all unresolved applications and live holds.

## Coverage and remaining work

| Roadmap | Working paths | Remaining scope |
|---|---|---|
| 02 | Existing restricted operators, academic references, settings and MFA | Institutional review, live provisioning, scoped staff and student account flows, recovery, delegation, approved media, templates and signatories |
| 03 | School-scoped academic masters, annual mapping, period and break defaults, curriculum and syllabus versions with review | Complete grade mappings and dependency checks, lifecycle changes, downstream publication and exports |
| 04 | Staff, initial appointments, qualifications, availability, workload limits, subject expertise, assignments, leave, student and guardian registration, roll ownership and subject assignment | Private document workflows, broader HR and placement history, duplicate resolution, linked accounts, bulk import, authorized reports and exports |
| 05 | Manual sessions, quota and capacity, snapshot, independent review, corrections, reservation, conversion, retry and finalization | Online intake and tracking, controlled uploads and verification, existing-student resolution, full correction and reversal, account provisioning and reports |
| 06–16 | Existing foundation layouts and document rendering proof | Public website and CMS integration, routine, question bank, question papers, examinations, results, printable ID cards, portals, live dashboard, promotion and release verification |

The demo uses sample school choices for gender, relationship, working days, manual review and a 24-hour hold. These are demonstration inputs. School policy must supply the real choices. The manual exercise records a reviewer's evidence reference. It does not upload or certify a document. New operator screens are school-wide and require the corresponding current grants. Narrow grants must never be widened to gain access.

The main verification commands are `python manage.py check_permission_registry`, `python manage.py makemigrations --check --dry-run`, `python manage.py migrate --noinput`, `python manage.py test tests` and `python demo.py --check`. Run these only on isolated development infrastructure. The school-wide username uniqueness warning auth.W004 is expected with the school-aware authentication flow. The full suite includes a reversible migration exercise and a two-operator last-seat test. CI also compares the protected layouts and checks browser and office document output. [PR #7](https://github.com/kawsarwasa/luminousidealschool/pull/7) contains the current verification history.
