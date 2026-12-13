> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M26-10 — Teacher Portal: Final Specification V1.0 DRAFT

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Scope and status
21 functions, 5 pages, 23 candidate fields/controls, 5 page-level output projections, 24 rules, 24 planned tests, 5 proposed contracts, 0 owned tables, 6 dialog candidates. No runtime verification.

## Normative step register
- [01_Function_List.md](01_Function_List.md)
- [02_Page_Inventory.md](02_Page_Inventory.md)
- [03_Page_Structure.md](03_Page_Structure.md)
- [04_Input_Specification.md](04_Input_Specification.md)
- [05_Output_Specification.md](05_Output_Specification.md)
- [06_Business_Rules.md](06_Business_Rules.md)
- [07_Module_Integration.md](07_Module_Integration.md)
- [08_Database_Mapping.md](08_Database_Mapping.md)
- [09_UI_UX_Wireframe.md](09_UI_UX_Wireframe.md)

## Lifecycle
authenticated active staff + current grant → owner command/read → logout/revoked; owner lifecycle retained.

## Functions
| Function | Label | Page | Action | Owner | Acceptance outcome |
| --- | --- | --- | --- | --- | --- |
| TEP-F-001 | Login and establish teacher scope | TEP-P-01 | login | M05 auth / M07 staff identity | Active staff and scoped grants required |
| TEP-F-002 | View own profile | TEP-P-01 | read_profile | M07 teacher profile | Private fields limited to authorized own access |
| TEP-F-003 | View assigned classes and subjects | TEP-P-01 | read_assignments | M07 assignment | Effective date and scope |
| TEP-F-004 | View assigned student lists | TEP-P-01 | read_students | M06 scoped student list / M07 grant | Only assigned class/subject access |
| TEP-F-005 | View personal routine | TEP-P-02 | read_routine | M14 routine | Published version and authorized overlays |
| TEP-F-006 | View workload | TEP-P-02 | read_workload | M07/M14 workload | Actual assigned teaching slots |
| TEP-F-007 | View notices | TEP-P-02 | read_notices | M02 notices | Published relevant audience |
| TEP-F-008 | Author question | TEP-P-03 | create_question | M17 question authoring | Reuse M17 validation and assignment scope |
| TEP-F-009 | View own question review status | TEP-P-03 | read_review | M17 review status | No unauthorized key or bank export |
| TEP-F-010 | Build authorized paper | TEP-P-03 | build_paper | M18 paper builder | Reuse M18 and exact M20 context |
| TEP-F-011 | Generate approved-bank paper proposal | TEP-P-03 | generate_paper | M19 generator | Reuse M19 policy and no AI |
| TEP-F-012 | View permitted paper | TEP-P-03 | read_paper | M18 artifact service | Action-specific question/key access, private export only |
| TEP-F-013 | View exam duty | TEP-P-04 | read_duty | M20 exam duties | Own assigned duty |
| TEP-F-014 | Enter permitted marks | TEP-P-04 | enter_marks | M20 marks | Reuse M20 assigned teacher and component validation |
| TEP-F-015 | View marks progress | TEP-P-04 | read_marks | M20 marks progress | Authorized class/subject only |
| TEP-F-016 | View permitted class results | TEP-P-04 | read_results | M21 scoped results | M21 publication and permission scope |
| TEP-F-017 | View leave balance | TEP-P-05 | read_leave | M09 leave balance | Own M09 authoritative balance |
| TEP-F-018 | Request leave | TEP-P-05 | request_leave | M09 leave request | Reuse M09 approval and overlap policy |
| TEP-F-019 | View leave status | TEP-P-05 | read_leave_status | M09 leave status | Own request history |
| TEP-F-020 | Change password or language | TEP-P-05 | change_preferences | M05 password/preferences | Reuse M05 validation |
| TEP-F-021 | Logout | TEP-P-05 | logout | M05 session | Revoke session per M05 |

## Proposed decisions
| Decision | Topic | Resolution | Acceptance fixture | Gap |
| --- | --- | --- | --- | --- |
| EX-D04 | Import and correction | Preview exact scoped spreadsheet rows, reject unknown IDs, duplicates and invalid marks; no formula execution; selected batch atomic. Correction after approval requires reason, authorized reviewer, new snapshot and impact notice; old result remains historical. | One invalid row prevents selected import; retry same operation produces no new changes; stale correction rejected. | G03,G08 |
| RP-D03 | Result publication and revision | Separate draft, reviewed, approved, published, superseded. New approved correction creates new result version; publish atomically changes current pointer; old result retained, portal shows current and explicitly allowed historical versions; marksheet uses approved exact version, promotion uses published applicable version. | Approved but unpublished result can be issued by authorized office, not student portal; new publish does not modify old PDF. | G03,G04,G05 |
| TEP-D01 | Teacher service reuse | Active staff and current action-specific grant + effective class/subject scope, deny default. Reuse owner forms/services for questions, papers, marks, leave; no new domain tables. Question-only access cannot imply key permission. | Teacher assigned math cannot enter unrelated English marks; inactive staff denied even with old session. | G08 |

## Final review boundary
Owner approval required for batch; independent semantic parity not proven. 00.06 physical schema and 00.07 permission/test verification outstanding. Canonical data sources, history and original UI preserved. No new feature outside master.


## Canonical portal routing (overrides earlier page-group labels)
| Function | Owner |
| --- | --- |
| TEP-F-001 | M05 auth / M07 staff identity |
| TEP-F-002 | M07 teacher profile |
| TEP-F-003 | M07 assignment |
| TEP-F-004 | M06 scoped student list / M07 grant |
| TEP-F-005 | M14 routine |
| TEP-F-006 | M07/M14 workload |
| TEP-F-007 | M02 notices |
| TEP-F-008 | M17 question authoring |
| TEP-F-009 | M17 review status |
| TEP-F-010 | M18 paper builder |
| TEP-F-011 | M19 generator |
| TEP-F-012 | M18 artifact service |
| TEP-F-013 | M20 exam duties |
| TEP-F-014 | M20 marks |
| TEP-F-015 | M20 marks progress |
| TEP-F-016 | M21 scoped results |
| TEP-F-017 | M09 leave balance |
| TEP-F-018 | M09 leave request |
| TEP-F-019 | M09 leave status |
| TEP-F-020 | M05 password/preferences |
| TEP-F-021 | M05 session |

## R2 final review reconciliation

All 21 existing functions retain IDs and now have action-specific output IDs and selected control mappings in Steps 04–05. TEP-D01: Resolve active staff, teacher extension and effective assignment at relevant academic/date context. Verify action-specific grant and exact class-subject pair, not Cartesian product of independently granted sets; recheck before mutation, download and after session change. M17 questions, M18 paper, M19 generation, M20 marks and M09 leave use canonical forms and services; no copied portal storage. Question read or paper build never implies answer-key export. M05 revocation effective even if outbox delivery delayed.

See Steps 06–09 for proposed decision enforcement, canonical integration, logical constraints, and critical dialog placement. All R1 planned tests remain unexecuted as application tests. No approval on behalf of owner; independent semantic review, physical database, permission registry, exact event names and full visual verification remain pending.
