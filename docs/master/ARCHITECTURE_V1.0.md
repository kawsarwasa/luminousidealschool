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

Use shared components and template inheritance. Original dashboard.html and index.html are protected design references; the owner-approved Original Design Protection policy below supersedes the prior emerald branding replacement. Preserve original red/blue/gold branding, logo, shell, typography, wave accents and responsive design.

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
| ARCH-013 | Preserve the original index.html and dashboard.html design, palettes, typography, logo, branding and layout; apply DP-001–015 project-wide. |
| ARCH-014 | Present proposed file/folder list before each step. |
| ARCH-015 | Push each explicitly approved documentation step as a separate Markdown file with tracker and change log updates; push approved implementation only after testing. |

## Approval gate

Before each step present scope, functions, inputs, outputs, database implications, design, integrations, files and acceptance tests. Wait for explicit APPROVE STEP before implementation; report actual results, then wait for ACCEPT STEP before proceeding. Follow the master prompt and latest accepted module specifications. No source changes or migrations in this documentation commit.

## Per-step documentation push policy — owner approved 2026-12-09

This policy supersedes the earlier final-documentation-only push cadence. ARCH-015 remains revised as above; ARCH-013 is additionally refined by the later owner-approved Original Design Protection policy. Save each explicitly approved requirements/design step as a separate Markdown file in GitHub immediately after approval, before advancing to the next step. This is standing authorization for documentation-only commits within the approved scope; no separate push confirmation is required for these approved step documents. Unapproved proposals must not be recorded as approved. Do not implement code during Phase 00.

Use docs/modules/Mxx_Module_Name/ with stable filenames:
01_Function_List.md, 02_Page_Inventory.md, 03_Page_Structure.md, 04_Input_Specification.md, 05_Output_Specification.md, 06_Business_Rules.md, 07_Module_Integration.md, 08_Database_Mapping.md, 09_UI_UX_Wireframe.md, 10_Final_Specification_V1.0.md.

Each file records step ID, revision, owner approval, stable IDs, approved decisions, unresolved dependencies and source references. Preserve existing accepted M01–M03 final documents. Do not backfill missing historical step files by guessing. Keep DEVELOPMENT_PROGRESS.md and CHANGE_LOG.md updated in the same commit. GitHub is the authoritative record of approved project decisions; preserve superseded decisions in Git history and document precedence explicitly.

Before committing, read current branch and existing files, verify scope and approvals, check for secrets and accidental changes. Commit only approved documentation. Use non-force updates, verify the resulting branch head and diff, report commit SHA and links. If write or verification fails, report the actual outcome; do not silently move on. Existing index.html, dashboard.html, logo, assets and application code must remain untouched during documentation pushes. Implementation commits still require explicit approval and actual testing; no destructive changes, migrations or deployment are authorized by this policy.

## Original design protection — owner approved 2026-12-09
The two owner-supplied reference images (home page and admin dashboard, attached in the review conversation) establish visual intent; the actual existing HTML/CSS and SVG logo are the implementation baseline. [index.html](https://github.com/kawsarwasa/luminousidealschool/blob/8b12ff7c92e67ad485c1449151fe52e7c7bb3fc1/index.html) blob 946ced8499c42c3c1997f8425d6eda00c6935c79; [dashboard.html](https://github.com/kawsarwasa/luminousidealschool/blob/8b12ff7c92e67ad485c1449151fe52e7c7bb3fc1/dashboard.html) blob 19da80880d74047c9958117703acfd209f2c9422. Images are referenced, not newly uploaded in this documentation commit. Preserve assets/school-logo.svg and existing asset paths. Original source takes precedence over earlier emerald replacement palette and semantic red-only instructions in M01–M04 historical specifications; other approved requirements unchanged. Red is an original brand/active-menu accent as well as appropriate error color; green for semantic success, not a replacement brand. New actions reuse original styling with distinct destructive confirmation. Public palette navy #082957, blue #06458C, red #CB0929, gold #F8CF10, ink #102449, muted #526176, border #E5E9EF, white #FFFFFF; Georgia/Times New Roman serif headings/nav, Arial/Helvetica body (15px base). Dashboard navy #073479, blue #0753A8, red #D70B26, gold #FFCF00, background #EDF2F9, white cards, ink #132344, muted #61718A, border #E1E6EF; original Arial/Helvetica 14px base and existing scoped Segoe UI stack; 236px sidebar, 69px topbar, 14px cards, original blue gradients, red/gold waves, logo, topbar and responsive behavior. Use actual CSS for exact component-level styling. No theme database fields, no unrelated redesign, no source change at Phase 00. Reference image attendance/fees data and sample names, contact, addresses, metrics are not requirements or real institution data. Functional content follows approved 27-module SRS; excluded attendance/fees/RFID etc remain excluded. Bengali font choice requires separate approval if needed. Exact browser visual comparison not yet executed.

| ID | Rule |
|---|---|
| DP-001 | Original index.html is public website master design reference. |
| DP-002 | Original dashboard.html is admin design reference. |
| DP-003 | Preserve both original palettes. |
| DP-004 | No unapproved font family change. |
| DP-005 | Preserve typography hierarchy, sizes and weights. |
| DP-006 | Protect original school logo and branding. |
| DP-007 | Preserve website header, hero, navigation and footer design. |
| DP-008 | Preserve dashboard sidebar, topbar and decorative waves. |
| DP-009 | New forms/buttons/tables/cards/modals use same design system. |
| DP-010 | No inconsistent module-specific theme. |
| DP-011 | Maintain distinct public/admin typography. |
| DP-012 | Reuse applicable components across modules. |
| DP-013 | Bangla font addition requires separate approval and design compatibility. |
| DP-014 | Responsive layout preserves visual identity. |
| DP-015 | Visual regression verification before/after approved design changes. |

| ID | Design acceptance criterion |
|---|---|
| DP-TC-001 | Original website palette preserved |
| DP-TC-002 | Original dashboard palette preserved |
| DP-TC-003 | Website font family/hierarchy correct |
| DP-TC-004 | Dashboard font family/hierarchy correct |
| DP-TC-005 | Original logo/branding intact |
| DP-TC-006 | Sidebar/topbar design consistent |
| DP-TC-007 | New form style consistent |
| DP-TC-008 | Button/card/table/modal consistent |
| DP-TC-009 | Bangla/English rendering correct |
| DP-TC-010 | Visual identity at desktop/tablet/mobile |
