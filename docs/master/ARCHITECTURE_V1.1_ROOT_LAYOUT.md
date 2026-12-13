# Root-level architecture amendment V1.1

Owner approved 2026-12-13: Techbari-style layout directly under the existing luminousidealschool repository; no backend/, frontend/ or apps/ wrapper. Supersedes ARCH-001 and physical path examples only. All other accepted rules and roadmap gates remain. The existing Django app ownership names are retained to avoid breaking the accepted database/service ownership mapping; related modules share apps. No accounts/fees/payroll business module, RFID or other excluded scope is introduced. The accounts app is identity and permissions only.

## Root layout

```text
luminousidealschool/ (repository root)
├── website/
├── cms/
├── dashboard/
├── schools/
├── accounts/
├── students/
├── staff/
├── hr/
├── admissions/
├── academics/
├── curriculum/
├── routines/
├── identification/
├── question_bank/
├── question_papers/
├── examinations/
├── results/
├── exam_documents/
├── seat_plans/
├── portals/
├── promotions/
├── core/
├── luminousidealschool/ (Django settings package only)
├── templates/{website,backoffice,student_portal,teacher_portal,shared}/
├── static/{website,admin,student_portal,teacher_portal,shared}/
├── database/{schema,erd,seed_data}/
├── docs/
├── tests/
├── scripts/
├── deployment/
├── assets/ (protected)
├── index.html (protected)
├── dashboard.html (protected)
├── manage.py (planned)
├── requirements.txt (planned)
└── .env.example (planned)
```

## Module ownership

| App | Module |
|---|---|
| website | M01 |
| cms | M02 |
| dashboard | M03 |
| schools | M04 |
| accounts | M05 |
| students | M06 |
| staff | M07–M08 |
| hr | M09 |
| admissions | M10–M11 |
| academics | M12 |
| curriculum | M13 |
| routines | M14–M15 |
| identification | M16 |
| question_bank | M17 |
| question_papers | M18–M19 |
| examinations | M20 |
| results | M21 |
| exam_documents | M22–M23 |
| seat_plans | M24 |
| portals | M25–M26 |
| promotions | M27 |

M16 is Printable ID; M19 is deterministic generation from approved questions, not AI. Shared staff and portal apps have separate role-specific screens. Reporting remains with owning modules. No extra report module. Keep original source HTML, branding, CSS cascade and assets unchanged. Template extraction and static wiring require visual regression in Phase 01.05. The package folder named luminousidealschool is only the Django settings package, not a nested project root.

## Checkpoint scope

Create additive directory markers only; no executable code, dependencies, settings, models, migrations or runtime changes. Markers do not imply implemented Django apps. Stack remains Django/PostgreSQL with exact supported versions to be verified in STEP 01.01. STEP 01.02 and later remain pending, and STEP 01.01 version verification is still open. Original design and historical module documents remain authoritative except superseded physical paths. No production deployment.
