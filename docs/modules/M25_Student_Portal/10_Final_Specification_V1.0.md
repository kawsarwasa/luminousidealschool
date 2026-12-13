> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M25-10 — Student Portal: Final Specification V1.0 DRAFT

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Scope and status
16 functions, 5 pages, 22 candidate fields/controls, 5 page-level output projections, 20 rules, 20 planned tests, 6 proposed contracts, 0 owned tables, 4 dialog candidates. No runtime verification.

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
authenticated active own session → authorized projection → logout/revoked; domain statuses read only.

## Functions
| Function | Label | Page | Action | Owner | Acceptance outcome |
| --- | --- | --- | --- | --- | --- |
| STP-F-001 | Login and establish student scope | STP-P-01 | login | M05 auth / M06 identity | Reuse M05, server-resolve linked student identity |
| STP-F-002 | View own profile | STP-P-01 | read_profile | M06 student profile | Deny arbitrary student ID |
| STP-F-003 | View academic history | STP-P-01 | read_history | M06 enrollment history | Own immutable enrollment records |
| STP-F-004 | View own subjects | STP-P-01 | read_subjects | M06 student subjects | Exact enrollment and subject list |
| STP-F-005 | View published routine | STP-P-02 | read_routine | M14 published routine | Current approved version for own section |
| STP-F-006 | View published syllabus | STP-P-02 | read_syllabus | M13 published syllabus | Applicable class/subject/medium only |
| STP-F-007 | View published notices | STP-P-02 | read_notices | M02 notices | Published and audience-appropriate |
| STP-F-008 | View exam routine and roll | STP-P-03 | read_exam | M20 examination | Own eligible candidate and published schedule |
| STP-F-009 | Download admit card | STP-P-03 | download_admit | M23 admit card | Own issue and current valid access |
| STP-F-010 | View published seat | STP-P-03 | read_seat | M24 seat plan | Only own seat from published plan |
| STP-F-011 | View published result | STP-P-04 | read_result | M21 published result | Own result only after publication |
| STP-F-012 | Download marksheet | STP-P-04 | download_marksheet | M22 marksheet | Own approved issue tied to published result |
| STP-F-013 | View historical result | STP-P-04 | read_history_result | M21 historical result | Historical own published version according to access policy |
| STP-F-014 | Change password | STP-P-05 | change_password | M05 password | Current password and M05 policy |
| STP-F-015 | Change language | STP-P-05 | change_language | M05 preferences | Supported preference only |
| STP-F-016 | Logout | STP-P-05 | logout | M05 session | Invalidate current session per M05 policy |

## Proposed decisions
| Decision | Topic | Resolution | Acceptance fixture | Gap |
| --- | --- | --- | --- | --- |
| RP-D03 | Result publication and revision | Separate draft, reviewed, approved, published, superseded. New approved correction creates new result version; publish atomically changes current pointer; old result retained, portal shows current and explicitly allowed historical versions; marksheet uses approved exact version, promotion uses published applicable version. | Approved but unpublished result can be issued by authorized office, not student portal; new publish does not modify old PDF. | G03,G04,G05 |
| MS-D02 | Artifact and replacement | Render private artifact after issue commit; checksum; retry same snapshot and issue no; do not claim ready while render failed. Reissue new record, reason, old status/lineage; same-byte reprint preferred. Recheck authorization at every download; no public URL. | Failed PDF then retry -> same issue number; revoked actor denied old file. | G05,G08 |
| STP-D01 | Student isolation | Server session identity resolves own student and historical enrollments; no client-supplied student identity trusted. Published authorized routine/syllabus/exam/seat/result, private valid own downloads only. No guardian portal, RFID, attendance, online exams, fees or question bank. | Change URL to other student -> forbidden/not found without leaking existence; unpublished result hidden. | G08 |
| PR-D03 | Historical correction | Preserve old enrollment, class, roll, subject, exam and issued documents; correction through approved M06 historical workflow, new revision/audit, no direct overwrite of old academic records. | Old marksheet remains unchanged after promotion; portal sees new year only after permitted state. | G07,G08 |

## Final review boundary
Owner approval required for batch; independent semantic parity not proven. 00.06 physical schema and 00.07 permission/test verification outstanding. Canonical data sources, history and original UI preserved. No new feature outside master.


## Canonical portal routing (overrides earlier page-group labels)
| Function | Owner |
| --- | --- |
| STP-F-001 | M05 auth / M06 identity |
| STP-F-002 | M06 student profile |
| STP-F-003 | M06 enrollment history |
| STP-F-004 | M06 student subjects |
| STP-F-005 | M14 published routine |
| STP-F-006 | M13 published syllabus |
| STP-F-007 | M02 notices |
| STP-F-008 | M20 examination |
| STP-F-009 | M23 admit card |
| STP-F-010 | M24 seat plan |
| STP-F-011 | M21 published result |
| STP-F-012 | M22 marksheet |
| STP-F-013 | M21 historical result |
| STP-F-014 | M05 password |
| STP-F-015 | M05 preferences |
| STP-F-016 | M05 session |

## R2 final review reconciliation

All 16 existing functions retain IDs and now have action-specific output IDs and selected control mappings in Steps 04–05. STP-D01: Bind student to M05 user_profiles.student_id; derive permitted enrollment from M06 server-side on every call. Year/exam filters restrict, never widen. Own routine and syllabus published, own exam roll/schedule, eligible current admit, own published seat, current published result, permitted historical versions only. Download rechecks owner, source state and artifact state; no public raw media URL. Password change and logout M05, language preference shared; no secrets in logs. No new portal-owned domain tables.

See Steps 06–09 for proposed decision enforcement, canonical integration, logical constraints, and critical dialog placement. All R1 planned tests remain unexecuted as application tests. No approval on behalf of owner; independent semantic review, physical database, permission registry, exact event names and full visual verification remain pending.
