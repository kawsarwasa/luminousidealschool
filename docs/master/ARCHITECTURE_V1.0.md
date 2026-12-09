# Master Project Architecture Specification V1.0

Approved by project owner — 2026-12-09. Luminous Ideal School, one Basic package, 27 modules. This is a requirements/design milestone, not implementation.

## Planned repository structure

```text
luminousidealschool/
├── frontend/
│   ├── public_website/
│   │   ├── pages/
│   │   ├── components/
│   │   ├── css/
│   │   ├── js/
│   │   └── assets/
│   ├── admin_dashboard/
│   │   ├── layouts/base.html
│   │   ├── components/
│   │   ├── pages/
│   │   ├── css/
│   │   └── js/
│   ├── student_portal/
│   ├── teacher_portal/
│   └── shared/
├── backend/
│   ├── config/
│   ├── apps/
│   │   ├── core/
│   │   ├── schools/
│   │   ├── accounts/
│   │   ├── website/
│   │   ├── cms/
│   │   ├── dashboard/
│   │   ├── students/
│   │   ├── staff/
│   │   ├── hr/
│   │   ├── admissions/
│   │   ├── academics/
│   │   ├── curriculum/
│   │   ├── routines/
│   │   ├── identification/
│   │   ├── question_bank/
│   │   ├── question_papers/
│   │   ├── examinations/
│   │   ├── results/
│   │   ├── exam_documents/
│   │   ├── seat_plans/
│   │   ├── portals/
│   │   └── promotions/
│   └── manage.py
├── database/
│   ├── schema/
│   ├── erd/
│   └── seed_data/
├── docs/
│   ├── master/
│   ├── modules/
│   ├── roadmap/
│   └── progress/
├── tests/
├── deployment/
├── README.md
├── .gitignore
└── .env.example
```

The tree is the approved target, not a claim that these application directories already exist. Existing root index.html, dashboard.html and assets must remain untouched in the documentation milestone. Physical relocation/refactoring requires separate Phase 01 approval; preserve rendering and asset paths. Use Django templates and static-file configuration with explicit frontend roots; one modular monolith, one central PostgreSQL database, not four separate applications. Redis/Celery and other tools remain subject to approved technical implementation steps. Database/schema contains design/reference material; Django app migrations are the authoritative executable schema. No live database dumps or secrets.

## Admin dashboard file layout

Under frontend/admin_dashboard/:
- layouts/base.html
- components/sidebar.html, topbar.html, footer.html, kpi_card.html, filter_bar.html, data_table.html, pagination.html, alerts.html
- pages/overview.html, student_overview.html, staff_overview.html, admission_overview.html, academic_overview.html, question_overview.html, examination_overview.html, result_overview.html, cms_overview.html, activity_approval.html, reports.html
- css/dashboard.css, layout.css, components.css, charts.css, responsive.css
- js/dashboard.js, sidebar.js, filters.js, charts.js, reports.js

Use shared components and template inheritance. Existing dashboard.html is the design reference. Approved palette: #103E80, #059669, #FFD21A, #F5F7FB, #FFFFFF, #172B4D. Preserve original school logo, shell, sidebar/topbar, wave accents and responsive design; approved emerald replaces obsolete red branding at the separately approved implementation step, not now.

## Backend app conventions

Typical app: __init__.py, apps.py, models.py, forms.py, views.py, urls.py, services.py, selectors.py, validators.py, permissions.py, serializers.py, admin.py, migrations/, tests/. Split complex files further when justified; do not create unnecessary empty files. Keep business logic and transactions in services, query logic in selectors, validation and permission checks in their appropriate layers. Related business modules can share an app. Auth accounts are not financial accounts.

## Approved architecture rules

| ID | Rule |
|---|---|
| ARCH-001 | Separate frontend and backend folders. |
| ARCH-002 | Separate public website and admin dashboard. |
| ARCH-003 | Separate student and teacher portals. |
| ARCH-004 | Separate HTML, CSS and JavaScript files wherever practical. |
| ARCH-005 | Separate business logic by backend app. |
| ARCH-006 | Reuse common components. |
| ARCH-007 | Do not duplicate database tables for the same information. |
| ARCH-008 | Keep migrations in the owning Django app. |
| ARCH-009 | Never push passwords, secret keys or database backups. |
| ARCH-010 | Inspect existing files before creating new files. |
| ARCH-011 | Do not change unrelated modules without approval. |
| ARCH-012 | Keep Git commit history of approved changes. |
| ARCH-013 | Preserve the approved dashboard theme, logo and design. |
| ARCH-014 | Present proposed file/folder list before each step. |
| ARCH-015 | Push each explicitly approved documentation step as a separate Markdown file with tracker and change log updates; push approved implementation only after testing. |

## Approval gate

Before each step present scope, functions, inputs, outputs, database implications, design, integrations, files and acceptance tests. Wait for explicit APPROVE STEP before implementation; report actual results, then wait for ACCEPT STEP before proceeding. Follow the master prompt and latest accepted module specifications. No source changes or migrations in this documentation commit.

## Per-step documentation push policy — owner approved 2026-12-09

This policy supersedes the earlier final-documentation-only push cadence. ARCH-001–014 remain unchanged; ARCH-015 is revised as above. Save each explicitly approved requirements/design step as a separate Markdown file in GitHub immediately after approval, before advancing to the next step. This is standing authorization for documentation-only commits within the approved scope; no separate push confirmation is required for these approved step documents. Unapproved proposals must not be recorded as approved. Do not implement code during Phase 00.

Use docs/modules/Mxx_Module_Name/ with stable filenames:
01_Function_List.md, 02_Page_Inventory.md, 03_Page_Structure.md, 04_Input_Specification.md, 05_Output_Specification.md, 06_Business_Rules.md, 07_Module_Integration.md, 08_Database_Mapping.md, 09_UI_UX_Wireframe.md, 10_Final_Specification_V1.0.md.

Each file records step ID, revision, owner approval, stable IDs, approved decisions, unresolved dependencies and source references. Preserve existing accepted M01–M03 final documents. Do not backfill missing historical step files by guessing. Keep DEVELOPMENT_PROGRESS.md and CHANGE_LOG.md updated in the same commit. GitHub is the authoritative record of approved project decisions; preserve superseded decisions in Git history and document precedence explicitly.

Before committing, read current branch and existing files, verify scope and approvals, check for secrets and accidental changes. Commit only approved documentation. Use non-force updates, verify the resulting branch head and diff, report commit SHA and links. If write or verification fails, report the actual outcome; do not silently move on. Existing index.html, dashboard.html, logo, assets and application code must remain untouched during documentation pushes. Implementation commits still require explicit approval and actual testing; no destructive changes, migrations or deployment are authorized by this policy.
