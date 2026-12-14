# Development Progress Tracker

Latest development checkpoint, 2026-12-14 · [Academic structure, staff, student enrollment and manual admission](ACADEMICS_AND_ENROLLMENT.md). Phases 02–06 and the Phase 14 admin overview have partial implementation. [PR #8](https://github.com/kawsarwasa/luminousidealschool/pull/8) restores the home layout and dashboard entry, with new publishing and online admission workflows. The later requirements and production release are still open.

Historical requirements snapshot, 2026-12-13. Phase 00 / STEP 00.07 complete (R1 acceptance); Phase 00 logical requirements accepted; Phase 01 Foundation authorized. This tracks accepted specifications, not completed software.

- Accepted modules: 27/27 (100%).
- Remaining module requirements: 0/27; all implementation and technical gates remain pending.
- M04 — School Configuration. M04-01 Function List approved (30 functions and 10 dependency findings); saved under docs/modules/M04_School_Configuration/01_Function_List.md.
- M04-02 Page Inventory approved (15 pages, 30 function mappings, 9 navigation groups, 10 dialogs, 12 acceptance criteria, architecture); checkpoint: docs/modules/M04_School_Configuration/02_Page_Inventory.md.
- M04-03 Page Structure approved: 15 pages, 70 actual sections (corrected summary count), 13 controls, 18 filter rules, 47 baseline field placements, 10 dialogs, 20 tests, common states/responsive layout; checkpoint: docs/modules/M04_School_Configuration/03_Page_Structure.md.
- M04-04 Input Specification approved: 80 field/control IDs (47+13+8+12), 30 input rules, 25 tests, 8 dependency findings, conditional/security specification; checkpoint: docs/modules/M04_School_Configuration/04_Input_Specification.md.
- M04-05 Output Specification approved: 51 outputs (15+12+10+8+6), 24 output rules, 24 tests, 8 findings, report design/filters; checkpoint: docs/modules/M04_School_Configuration/05_Output_Specification.md.
- M04-06 Business Rules approved: 110 rules, 40 tests, 12 decisions, 8 findings, readiness, approval matrix, version/security; checkpoint: docs/modules/M04_School_Configuration/06_Business_Rules.md.
- M04-07 Module Integration approved: 26 module mappings, 15 contracts, 16 event families, 14 payload fields, 12 request/12 response fields, 9 statuses, 51 output traceability, 30 rules, 24 tests, 10 findings; checkpoint: docs/modules/M04_School_Configuration/07_Module_Integration.md.
- M04-08 Database Mapping Revision 02 approved: 22 table designs (16+4+2), 7 columns, 2 nullable modifications, 84 field IDs (80+4), 51 outputs, 24 constraints, 16 indexes, 30 DB rules, 32 DB tests; 15 DP rules and 10 DP tests. Checkpoint: docs/modules/M04_School_Configuration/08_Database_Mapping.md. Original design precedence applies project-wide.
- M04-09 UI/UX Wireframe approved: 15 pages, 70 sections, 9 navigation groups, 10 dialogs, 84 inputs, 51 outputs, 22 components, 25 UX rules, 30 tests, original design and responsive layout. Checkpoint: docs/modules/M04_School_Configuration/09_UI_UX_Wireframe.md.
- M04-10 Final Specification V1.0 accepted; checkpoint: docs/modules/M04_School_Configuration/10_Final_Specification_V1.0.md. All ten requirements steps accepted. 207 module test requirements and 10 project-wide design tests, none executed. Carry-forward decisions retained.
- M05-01 Function List approved: 38 functions, 12 dependency findings, dynamic roles and object-level scope, single/multi-user approval, security, module integration and original design protection. Checkpoint: docs/modules/M05_User_Permission_Management/01_Function_List.md.
- M05-02 Page Inventory approved: 18 pages, 38 function mappings, 5 admin navigation groups, 12 dialogs, 14 acceptance criteria, routes/file ownership/security/design. Checkpoint: docs/modules/M05_User_Permission_Management/02_Page_Inventory.md.
- M05-03 Page Structure approved: 18 pages, 73 sections, 16 filter/context controls, 18 baseline placements, 12 dialog structures, 20 filter rules, 24 tests, 8 findings, common states/security/design. Checkpoint: docs/modules/M05_User_Permission_Management/03_Page_Structure.md.
- M05-04 Input Specification approved: 70 IDs (18 baseline + 22 additional + 16 filter/context + 14 automatic), 18 page/12 dialog mappings, password/MFA/role/scope security, 36 rules, 32 tests, 10 findings, preliminary storage and original design. Checkpoint: docs/modules/M05_User_Permission_Management/04_Input_Specification.md.
- M05-05 Output Specification approved: 52 output IDs (18+8+9+12+5), calculation/security, 18 page/12 dialog mappings, 30 rules, 28 tests, 10 findings, source mapping and original design. Checkpoint: docs/modules/M05_User_Permission_Management/05_Output_Specification.md.
- M05-06 Business Rules approved: 100 rules, 12 decisions, 40 tests, 10 findings; lifecycle, role/scope, approval, last-admin, password recovery, TOTP/MFA, sessions, audit/report security and atomic integration. Checkpoint: docs/modules/M05_User_Permission_Management/06_Business_Rules.md.
- M05-07 Module Integration approved: 26 module mappings, 16 contracts, 16 event families, 14 envelope fields, 12 request/12 response fields, 10 statuses, 52 output mappings, 30 rules, 30 tests, 12 findings, existing contracts/shared events/design. Checkpoint: docs/modules/M05_User_Permission_Management/07_Module_Integration.md.
- M05-08 Database Mapping approved: 21 objects (19 physical + 2 derived views), 5 new tables, 25 columns, 3 definition changes, 71 input/52 output mappings, 28 constraints, 18 indexes, 30 rules, 34 tests, 12 dependency decisions, grant-specific scope/revision/atomic shared infrastructure and design. Checkpoint: docs/modules/M05_User_Permission_Management/08_Database_Mapping.md.
- M05-09 UI/UX Wireframe approved: 18 wireframes, 73 sections, 5 navigation groups, 12 dialogs, 71 inputs, 52 outputs, 24 components, 25 UX rules, 32 tests, 6 findings, responsive/common states and original effective CSS reconciliation. Checkpoint: docs/modules/M05_User_Permission_Management/09_UI_UX_Wireframe.md. Architecture and master prompt design references reconciled.
- M05-10 Final Specification V1.0 accepted: 38 functions, 18 pages, 73 sections, 71 inputs, 52 outputs, 271 rules, 234 planned tests, 14 reconciliations, 80 recorded findings, all approved specifications and original design retained. Checkpoint: docs/modules/M05_User_Permission_Management/10_Final_Specification_V1.0.md. All ten requirements steps accepted.
- M06-01 Function List approved: 40 functions, 12 findings, 30 baseline inputs, seven baseline table designs, permanent identity/guardian/enrollment/roll/subjects/import/history/account/admission/promotion/security and original design. Checkpoint: docs/modules/M06_Student_Management/01_Function_List.md.
- M06-02 Page Inventory approved: 11 pages, 40 function mappings, four navigation groups, 12 dialogs, 14 tests, profile-based navigation, routes/file ownership, cross-module compatibility/security/design. Checkpoint: docs/modules/M06_Student_Management/02_Page_Inventory.md.
- M06-03 Page Structure & Filter Applicability approved: 11 pages, 57 sections, 19 controls, 30 baseline placements, 12 dialogs, 24 rules, 24 tests, 8 findings, conditional academic filters, common states/security/design. Checkpoint: docs/modules/M06_Student_Management/03_Page_Structure.md.
- M06-04 Input Specification approved: 88 IDs (30 baseline, 23 additional, 19 filter/context, 16 automatic), 11 page and 12 dialog mappings, 40 validation rules, 36 tests, 10 findings, guardian/enrollment/age/private file/import policies and preliminary storage/design. Checkpoint: docs/modules/M06_Student_Management/04_Input_Specification.md.
- M06-05 Output Specification approved: 56 outputs (11 page, 12 summary, 12 table, 16 automatic, 5 report), 11 page and 12 dialog mappings, 32 rules, 30 tests, 10 findings, calculations, sources, reporting/security/compatibility/design. Checkpoint: docs/modules/M06_Student_Management/05_Output_Specification.md.
- M06-06 Business Rules approved: 110 rules, 12 decisions, 40 tests, 12 findings; identity, guardians, profile/enrollment lifecycle, dates/roll/capacity/subjects, atomic import, security, canonical ownership and history/design. Checkpoint: docs/modules/M06_Student_Management/06_Business_Rules.md.
- M06-07 Module Integration approved: 26 module mappings, 18 contracts, 18 event families, 14 shared envelope fields, 12 request/12 response fields, 10 statuses, 56 output mappings, 32 rules, 36 tests, 12 findings; canonical conversion/capacity/eligibility/history/promotion, atomic shared events and compatibility/design. Checkpoint: docs/modules/M06_Student_Management/07_Module_Integration.md.
- M06-08 Database Mapping approved: 20 table designs (7 existing, 6 new, 7 shared), 15 additional columns, 4 constraint changes, 88 input/56 output mappings, 32 constraints, 20 index candidates, 36 rules, 40 tests, 12 decisions; historical integrity, idempotency, ERD, transactions/revision/migration/security/design. Checkpoint: docs/modules/M06_Student_Management/08_Database_Mapping.md.
- M06-09 UI/UX Wireframe approved: 11 wireframes, 57 sections, 4 nav groups, 7 profile views, 12 dialogs, 88 input/56 output placements, 26 component mappings, 28 rules, 36 tests, 8 findings, 11 common states, responsive/accessibility/compatibility/original design. Checkpoint: docs/modules/M06_Student_Management/09_UI_UX_Wireframe.md.
- M06-10 Final Specification V1.0 accepted: 40 functions, 11 pages, 57 sections, 88 inputs, 56 outputs, 302 rules, 256 planned tests, 84 findings, 16 reconciliations, original design and all nine approved specifications retained. Checkpoint: docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md. All ten requirements steps accepted.
- Current checkpoint: STEP 00.07 R1 and seven decisions owner-accepted; Phase 00 complete as logical design milestone; Phase 01 authorized. See [acceptance](../master/permissions/STEP_00.07_R1/ACCEPTANCE.md) and [Phase 00](../master/PHASE_00_FINAL_ACCEPTANCE.md).
- All application implementation and runtime tests remain pending; the repository's existing HTML is a prototype.

| Module | Name | Requirements status | Implementation |
|---|---|---|---|
| M01 | Public Website | Final specification accepted | Not verified / pending |
| M02 | Content Management System | Final specification accepted | Not verified / pending |
| M03 | Admin Dashboard | Final specification accepted | Not verified / pending |
| M04 | School Configuration | Final specification accepted (10/10) | Not verified / pending |
| M05 | User & Permission Management | Final specification accepted (10/10) | Not verified / pending |
| M06 | Student Management | Final specification accepted (10/10) | Not verified / pending |
| M07 | Teacher Management | R3 final specification accepted (10/10); verification carry-forward | Not verified / pending |
| M08 | Employee Management | R3 final specification accepted (10/10); verification carry-forward | Not verified / pending |
| M09 | HR Management | R3 final specification accepted (10/10); verification carry-forward | Not verified / pending |
| M10 | Manual Admission | R3 final specification accepted (10/10); verification carry-forward | Not verified / pending |
| M11 | Online Admission | R2 final specification accepted (10/10); verification carry-forward | Not verified / pending |
| M12 | Class & Subject Management | R2 final specification accepted (10/10); verification carry-forward | Not verified / pending |
| M13 | Curriculum & Syllabus | R2 final specification accepted (10/10); verification carry-forward | Not verified / pending |
| M14 | Manual Class Routine | R1 final specification accepted (10/10); verification carry-forward | Not verified / pending |
| M15 | Automatic Class Routine | R1 final specification accepted (10/10); verification carry-forward | Not verified / pending |
| M16 | Printable ID Card Generator | R1 final specification accepted (10/10); verification carry-forward | Not verified / pending |
| M17 | Question Bank | R1 final specification accepted (10/10); verification carry-forward | Not verified / pending |
| M18 | Manual Question Paper Builder | R1 final specification accepted (10/10); verification carry-forward | Not verified / pending |
| M19 | Automatic Question Generator | R1 final specification accepted (10/10); verification carry-forward | Not verified / pending |
| M20 | Examination Management | R2 final specification accepted (10/10); verification carry-forward | Not verified / pending |
| M21 | Automatic Result Processing | R2 final specification accepted (10/10); verification carry-forward | Not verified / pending |
| M22 | Marksheet Generator | R2 final specification accepted (10/10); verification carry-forward | Not verified / pending |
| M23 | Admit Card Generator | R2 final specification accepted (10/10); verification carry-forward | Not verified / pending |
| M24 | Automatic Seat Plan | R2 final specification accepted (10/10); verification carry-forward | Not verified / pending |
| M25 | Student Portal | R2 final specification accepted (10/10); verification carry-forward | Not verified / pending |
| M26 | Teacher Portal | R2 final specification accepted (10/10); verification carry-forward | Not verified / pending |
| M27 | Student Promotion | R2 final specification accepted (10/10); verification carry-forward | Not verified / pending |

M03: all ten requirements review stages accepted, with explicit carry-forward verification findings (original 30 function IDs, earlier filter/page mapping reconciliation, 10 source schema gaps, and browser-rendered verification). 42 input IDs, 85 outputs, 100 BRs, 19 source contracts, 20 events, 24 integration rules, zero new M03 tables, 20 index candidates, 12 unique constraints, 24 DB rules, 11 wireframes, 20 components, 20 UX rules; 81 planned tests, none executed as runtime tests.

M01 and M02 final specifications were accepted in prior reviews. Original files retain their historical compilation status; this register records subsequent acceptance. Approved architecture V1.0 and ARCH-001–015 are binding. M16 printable ID card replaces the earlier RFID proposal. Latest accepted module specs override older draft provisions only where explicitly approved. No unapproved assumptions or missing IDs are to be silently treated as verified.

## M04 step tracker

| Step | Status |
|---|---|
| M04-01 Function List | Approved; documentation checkpoint |
| M04-02 Page Inventory | Approved; documentation checkpoint |
| M04-03 Page Structure & Filter Applicability | Approved; documentation checkpoint |
| M04-04 Input Specification | Approved; documentation checkpoint |
| M04-05 Output Specification | Approved; documentation checkpoint |
| M04-06 Business Rules | Approved; documentation checkpoint |
| M04-07 Module Integration | Approved; documentation checkpoint |
| M04-08 Database Mapping | Approved; documentation checkpoint |
| M04-09 UI/UX Wireframe | Approved; documentation checkpoint |
| M04-10 Final Documentation | Accepted; documentation checkpoint |

Owner-approved per-step documentation push policy is effective 2026-12-09. ARCH-015 is revised; the master prompt and architecture specify the checkpoint. No implementation, migration or runtime test was performed. Historical next-step instruction superseded by owner-approved M07–M13 batch exception; see current checkpoint above.

## M05 step tracker

| Step | Status |
|---|---|
| M05-01 Function List | Approved; documentation checkpoint |
| M05-02 Page Inventory | Approved; documentation checkpoint |
| M05-03 Page Structure & Filter Applicability | Approved; documentation checkpoint |
| M05-04 Input Specification | Approved; documentation checkpoint |
| M05-05 Output Specification | Approved; documentation checkpoint |
| M05-06 Business Rules | Approved; documentation checkpoint |
| M05-07 Module Integration | Approved; documentation checkpoint |
| M05-08 Database Mapping | Approved; documentation checkpoint |
| M05-09 UI/UX Wireframe | Approved; documentation checkpoint |
| M05-10 Final Documentation | Accepted; documentation checkpoint |

## M06 step tracker

| Step | Status |
|---|---|
| M06-01 Function List | Approved; documentation checkpoint |
| M06-02 Page Inventory | Approved; documentation checkpoint |
| M06-03 Page Structure & Filter Applicability | Approved; documentation checkpoint |
| M06-04 Input Specification | Approved; documentation checkpoint |
| M06-05 Output Specification | Approved; documentation checkpoint |
| M06-06 Business Rules | Approved; documentation checkpoint |
| M06-07 Module Integration | Approved; documentation checkpoint |
| M06-08 Database Mapping | Approved; documentation checkpoint |
| M06-09 UI/UX Wireframe | Approved; documentation checkpoint |
| M06-10 Final Documentation | Accepted; documentation checkpoint |

## M07 step tracker

| Step | Status |
|---|---|
| M07-01 Function List | R3 accepted; documentation checkpoint |
| M07-02 Page Inventory | R3 accepted; documentation checkpoint |
| M07-03 Page Structure & Filter Applicability | R3 accepted; documentation checkpoint |
| M07-04 Input Specification | R3 accepted; documentation checkpoint |
| M07-05 Output Specification | R3 accepted; documentation checkpoint |
| M07-06 Business Rules | R3 accepted; documentation checkpoint |
| M07-07 Module Integration | R3 accepted; documentation checkpoint |
| M07-08 Database Mapping | R3 accepted; documentation checkpoint |
| M07-09 UI/UX Wireframe | R3 accepted; documentation checkpoint |
| M07-10 Final Documentation | R3 accepted; documentation checkpoint |


## M07–M10 R3 accepted batch checkpoint

All 40 canonical step files accepted, including B-01–B-16. Requirements acceptance only; all implementation and remaining technical verification pending. M11–M13 next authorized batch, no intermediate approvals, no draft push. [Policy](../master/BATCH_DOCUMENTATION_POLICY_M07-M13.md).


## M11–M13 R2 accepted batch checkpoint

All 30 canonical step files accepted, including 19 decisions. 329 static assertions and 203 planned fixtures are documentation evidence only; technical/institution-policy verification and implementation remain pending. STEP 00.03 closed as requirements milestone. M14–M19 next authorized batch, no intermediate approvals, no draft push. [Policy](../master/BATCH_DOCUMENTATION_POLICY_M14-M19.md).


## M14–M19 R1 accepted batch checkpoint

All 60 canonical step files accepted, including R-01–04, I-01–02, Q-01–02 and P-01–05. R1 documents record 66 structural checks and 231 planned fixtures; neither constitutes runtime verification. Remaining technical findings in 03_Master_Quality_Gaps.md are retained for 00.06/00.07 and the relevant implementation phases. STEP 00.04 closed as requirements milestone. M20–M27 next authorized batch, no intermediate approvals, no draft push. [Policy](../master/BATCH_DOCUMENTATION_POLICY_M20-M27.md).


## M20–M27 R2 accepted batch checkpoint

All 80 canonical step files and 18 decisions accepted. R2 records 386 static/logic assertions and 213 planned scenarios; no runtime verification implied. Retain technical gaps for STEP 00.06/00.07 and applicable implementation phases. STEP 00.05 closed as requirements milestone. All 27 module specifications accepted, not implemented. STEP 00.06 authorized for database dictionary, ERD and business rules consolidation; no unapproved schema amendment, source change, migration, or draft push. Original roadmap unchanged. STEP 00.07 and Phase 00 final acceptance remain pending.


## STEP 00.06 R4 accepted checkpoint

The owner explicitly accepted the R4 logical design, including all 220 table proposals and 18 reconciliation decisions. Preserve original review content and read acceptance record with R4 refinements and implementation gate register; historical proposal labels are superseded only for approval status. 62 original R4 manifest hashes checked, 63 text/diagram documentation members in checkpoint. Historical R2/R3 archives retained separately with hashes, not duplicated on main. All physical SQL, migration, concurrency, runtime and independent verification remain pending as specified. STEP 00.07 permission registry, authority matrix and acceptance fixtures authorized for review; no draft push before acceptance, no source changes, no Phase 01 coding authorization.


Owner's explicit 2026-12-13 authorization: “purata sesh koro, sudhu github permission jodi lage tobe ask korbe, na hole road map onujai sesh koro. complete project. all permitted.” This accepts STEP 00.07 R1 and P007-01–07, and the Phase 00 logical requirements baseline; it authorizes continued implementation in the original roadmap order without repeated per-step approval requests for approved scope. All security, migration, testing, data integrity, design protection, release and Git verification gates remain mandatory. No new modules, invented policy, unverified production readiness or secret material. Phase 01 authorized. See docs/master/PHASE_00_FINAL_ACCEPTANCE.md.


## 2026-12-13 — Owner-approved root layout amendment

Use docs/master/ARCHITECTURE_V1.1_ROOT_LAYOUT.md as the latest physical layout authority. Root-level Django apps, central templates/ and static/, no frontend/backend/apps wrapper. This supersedes ARCH-001 and old physical paths only. Retain approved module ownership, original design, exclusions and verification gates. Additive directory markers only; STEP 01.01 version verification and subsequent executable foundation remain pending.


## Foundation UI, CI and rendering candidate (01.05–01.07)

Base `f3124c4b277a1da536b1bb5fffd7600ba3362a1c` contains the school and identity migrations from PR #1. The earlier PostgreSQL 16 foundation check on its change head passed ([run 49106476419](https://github.com/kawsarwasa/luminousidealschool/actions/runs/49106476419)). This supersedes the earlier layout-only status.

This batch implements the public Bengali/English base and homepage, reusable backoffice shell, original styles and static asset discovery. Mock figures and unpublished school information are absent. The protected reference pages have no application routes. No database changes. Runtime requirements pinned. CI now exercises browser interaction and DOCX/PDF rendering as well as the PostgreSQL suite.

Local evidence: 11 Django/Python tests passed with Django 6.0.3 and temporary SQLite settings. Chromium compared branding and exercised both menus and the language switch at 1440×900 and 390×844 using responses from Django's test client. Chromium rendered the Bengali PDF with a stacked fraction and superscript; editable DOCX XML passed structural assertions. The PostgreSQL/5.2 suite and office-rendered DOCX require the current branch CI result. Next after these gates: STEP 02.01 school identity. Full M01, M03, authorization and school UAT remain open.


## Verified foundation and school identity candidate

PR #2 merged at `5a940557bd8da31a539fcf2a4e2b78e5543c0df9`. [CI 49108602695](https://github.com/kawsarwasa/luminousidealschool/actions/runs/49108602695) passed on `0a1382dd283449af294e520538a7ce69db85cf21`: 11 tests, PostgreSQL migrations/drift, desktop/mobile brand and navigation comparisons, browser PDF and LibreOffice DOCX-to-PDF checks. CI artifact: foundation-rendering. This verifies foundation deliverables, not school UAT or completed business modules.

STEP 02.01 (partial): verified board reference model, conditional EIIN uniqueness, identity field validation and read-only preflight. Migration schools.0002 preserves existing IDs; conflicts stop the migration before writes. No unverified board list or official EIIN format seeded. Profile approval/apply, logo and seal references remain with M04/M05 and private media. STEP 02.02 (partial): new password validation respects the approved 15–128 character range and Unicode. No interactive login or permissions are enabled by this batch.

Files: schools models, forms, validators, management command and migration; accounts password validator and project settings; school identity/migration/password tests and README. Local: 19 tests passed under temporary SQLite/Django 6, migration consistency clean. Next: trusted school resolution, authentication challenges, throttling, MFA and session lifecycle, then action registry review and scope enforcement.


## School identity verification and M05 primary credential candidate

PR #3 merged at `b0644cacff06f048fd7636733a437a5e2a270711`. [CI 49109084334](https://github.com/kawsarwasa/luminousidealschool/actions/runs/49109084334) passed 19 tests, PostgreSQL migration and legacy upgrade checks, and the browser/document suite on `69bae7bc781009aa0a1a7d6e7e0527def9820389`. Main also passed [run 49109369486](https://github.com/kawsarwasa/luminousidealschool/actions/runs/49109369486).

STEP 02.02 in progress. The server resolves LUMINOUS_SCHOOL_ID. A successful primary check issues only a hashed, revision-bound ten-minute challenge; it cannot create an authorized session. PostgreSQL's policy row lock serializes denial counters across workers; the source is the transport peer. Five consecutive failures trigger the approved 15-minute cooldown for the source or account. A later blocked attempt cannot extend the cooldown. No cross-school selection, session issuance, portal grant or last-login update occurs here.

Physical changes: accounts.0002 adds school_security_policies, login_events and authentication_challenges, the composite user target, PostgreSQL same-school foreign keys, append-only log protection and counter lookup indexes. New implementation: accounts/primary.py and schools/context.py; settings and .env.example define the trusted deployment parameter. Tests cover missing context, failure persistence, separate limits, cooldown, restricted challenges and the physical PostgreSQL guards. SQLite smoke run: 24 passed, 2 PostgreSQL-only tests skipped. PR CI runs both guards, including eight concurrent requests. Schema drift check passed locally.

Owner designated their own independent reviewer for the 733 proposed permission entries. No registry seed or user grant has been applied. Required review inputs are the existing 04_Grantable_Permission_Registry.csv, 07_Approval_Authority_Matrix.csv and 11_Master_Authorization_and_Role_Policy.md in docs/master/permissions/STEP_00.07_R1. Record the reviewed revision, accepted scope/authority/MFA decisions and any corrections before enabling grants. Next security work: MFA verification/enrollment, challenge consumption and full-session eligibility, subject to scope and policy gates.


### Enrolled second-factor verification (STEP 02.02)

The primary-only candidate passed the PostgreSQL/browser/document suite in [run 49109645949](https://github.com/kawsarwasa/luminousidealschool/actions/runs/49109645949) on `e025d69f3a0b21ddce6e66f174b94f76b9d0461a`. The follow-up adds accounts/mfa.py, a matching tenant FK on mfa_credentials in accounts.0003, a dedicated rotated-key configuration and tests/test_enrolled_totp.py. Verify six-digit/30-second TOTP with one adjacent interval tolerance, atomically persist a monotonic accepted step and consume the restricted challenge within five minutes. Recheck school, eligibility, password change, revision and credential status. Checks include ciphertext substitution, replay across different challenges, missing keys and throttling. No portal session, recovery channel or permission seed is created. Local suite: 28 passed, 3 PostgreSQL-only tests deferred to PR CI. Pending for M05: verified initial enrollment/recovery, eligibility and MFA-aware session/permission issuance.


## M05 role storage and independent review checkpoint

PR #4 merged at `ae5d6dae9e4e33793da0966f83bcee4874da3faf`. [Run 49109925875](https://github.com/kawsarwasa/luminousidealschool/actions/runs/49109925875) passed against `f5cb241bb31cdc3797f90cde38b7499c6e0f4c79`: PostgreSQL migrations, concurrent source throttling, one-time TOTP consumption, all 31 tests and visual/document regression. These services do not expose a login page or grant a portal session.

STEP 02.03 (partial): accounts.0004 creates roles, permissions, user_roles and role_permissions with school-scoped uniqueness, composite tenant FKs and no seed data. New roles start with no grants. `accounts/access_models.py` defines the physical models. `accounts/registry_review.py` and the read-only `check_permission_registry` command verify the canonical partition and workflow references. `tests/test_role_registry.py` exercises source reconciliation, zero default grants, role naming and cross-school assignments. Local: 30 passed, four PostgreSQL-only tests deferred to PR CI; no migration drift.

Designated school reviewer handoff (G06-02). Reconciled 839 actions, 733 grantable records, 106 non-grantable paths and 19 approval workflows. Of the grantable rows, 128 have YES_PROPOSED for privileged MFA and 605 require the M05 baseline or institution policy. Review action semantics, exact object/academic scope, sensitive MFA, delegation, self-approval and independent review requirements against the original module workflows. Record the repository revision and approved corrections. Do not translate the 605 policy labels to false. No real school roles, permissions or credentials are provisioned. After the decision, apply only the reviewed seed and complete authorization-aware login/session issuance, MFA enrollment/recovery and the remaining roadmap.


### Verified continuation checkpoint

Implementation commit `7b112de71ee1b5ddce0dce1b502af9d30d5453cc` passed [PostgreSQL CI run 49110287156](https://github.com/kawsarwasa/luminousidealschool/actions/runs/49110287156) in PR #5. PostgreSQL 16.16 applied the migrations; no drift; all 34 automated tests passed, including all four PostgreSQL-only cases. Chromium desktop/mobile and both PDF renderer checks passed. On the reviewed tree, index.html, dashboard.html and all four original assets match their pre-implementation Git blob IDs.

Next decision: independent reviewer to return the reviewed registry revision and action/scope/MFA/approval decisions under G06-02. No roles or permissions were seeded by the implementation. Next user-facing outcome: enroll an authorized operator, establish an eligible session, and open the permitted school configuration screens. MFA enrollment and verified recovery, session lifecycle and grant-specific enforcement are still incomplete. M01/M03 have base layouts; the 27 functional modules, school UAT and production release are not accepted.

## 2026-12-14 — Phase 02 implementation checkpoint, PR #6

The previous status about absent operator routes is superseded for this checkpoint. School-scoped operator access now has a two-step HTTP sign-in, first authenticator setup, private invitations, verified password recovery, session revalidation and logout. Generic authentication remains disabled. G06-02 remains a deployment dependency. The user reports that independent review has finished. Its actual decision record and approved provisioning inputs have not been supplied to this implementation. No production grants have been seeded.

| Step | Implemented and exercised | Still open |
|---|---|---|
| 02.01 | Profile edit, draft, return and revision, independent approval, apply, version, immutable history and transactional outbox | Approved private media, logo, seal and publication integration |
| 02.02 | Password verification, first TOTP enrollment, login, logout, protected office, activation, email reset queue, idle/absolute session controls | Real delivery, verified administrative recovery, all identity types and in-session step-up |
| 02.03 | Review matching, initial explicit roles, operator directories, empty role creation, rename and unused-role retirement | Review evidence, ongoing delegation, assignment changes and last-admin decisions |
| 02.04 | Current complete school grant paths, same-school references and object checks for implemented screens | M12 class/subject references, M07 assignment and linked owner scopes |
| 02.05 | Draft academic year, activation with active-year handover, medium enable/default | Overlap dependency review, archive and operational medium disable |
| 02.06 | Seven weekday states, draft-year calendar, holiday creation/cancellation, inclusive deduplicated totals | School holiday codes, publish conflicts and calendar edits for operational years |
| 02.07 | Language, date and time settings, versioned direct save | Shared consumption across future screens |
| 02.08 | Template families, draft creation with authorized size mapping and escaped sample preview | Official format registry, signatories, issued snapshots and full version lifecycle |

Verification on an isolated PostgreSQL 16.2 instance with Django 5.2.20 and Python 3.12 included forward migrations, reversal of the new migrations on an empty development database, reapplication, no model drift and 54 passing tests. GitHub runs the pinned Python 3.13 suite and rendering checks. See [PR #6](https://github.com/kawsarwasa/luminousidealschool/pull/6) for the current commit's CI status and [operator setup](PHASE_02_OPERATORS.md) for prerequisites. Existing auth.W004 is retained. No school UAT or release claim. All later phases remain subject to the approved roadmap.
