> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M22-10 — Marksheet Generator: Final Specification V1.0 DRAFT

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Scope and status
16 functions, 4 pages, 21 candidate fields/controls, 4 page-level output projections, 19 rules, 19 planned tests, 3 proposed contracts, 3 owned tables, 8 dialog candidates. No runtime verification.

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
preview (no issue) → issued/render pending → artifact ready or failed → superseded/revoked; retry same issued record.

## Functions
| Function | Label | Page | Action | Owner | Acceptance outcome |
| --- | --- | --- | --- | --- | --- |
| MS-F-001 | List eligible approved results | MS-P-01 | read_eligible | M22 issue service | No draft result; office eligibility differs from portal publication |
| MS-F-002 | Select individual student | MS-P-01 | select_student | M22 issue service | Exact candidate and approved result revision |
| MS-F-003 | Select bulk candidates | MS-P-01 | select_bulk | M22 issue service | Authorized scope and explicit selection |
| MS-F-004 | Select approved template | MS-P-02 | select_template | M22 preview with M04 | Pinned template family/version and allowed document type |
| MS-F-005 | Resolve authorized signature | MS-P-02 | select_signature | M22 preview with M04 | Effective dates and permitted document type |
| MS-F-006 | Preview marksheet | MS-P-02 | preview | M22 preview with M04 | Show exact approved result and document data, no recalculation |
| MS-F-007 | Validate issue readiness | MS-P-02 | validate | M22 preview with M04 | Missing fields or signatory blocks issue |
| MS-F-008 | Issue individual marksheet | MS-P-03 | issue | M22 issue service | Unique document number and immutable snapshot |
| MS-F-009 | Issue selected bulk | MS-P-03 | bulk_issue | M22 issue service | Validate all selected records and idempotent operation |
| MS-F-010 | Render PDF | MS-P-03 | render | M22 issue service | Use pinned snapshot and template |
| MS-F-011 | Retry failed artifact | MS-P-03 | retry_render | M22 issue service | Do not allocate another issue number |
| MS-F-012 | Print or download | MS-P-03 | download | M22 issue service | Private per-request permission |
| MS-F-013 | View issue register | MS-P-04 | read_history | M22 revision service | Filter approved access |
| MS-F-014 | Request reissue | MS-P-04 | request_revision | M22 revision service | Reason and original version required |
| MS-F-015 | Issue authorized new revision | MS-P-04 | revise | M22 revision service | Supersede old without overwrite |
| MS-F-016 | Serve portal download | MS-P-04 | portal_download | M22 revision service | Published result, own record and current access |

## Proposed decisions
| Decision | Topic | Resolution | Acceptance fixture | Gap |
| --- | --- | --- | --- | --- |
| RP-D03 | Result publication and revision | Separate draft, reviewed, approved, published, superseded. New approved correction creates new result version; publish atomically changes current pointer; old result retained, portal shows current and explicitly allowed historical versions; marksheet uses approved exact version, promotion uses published applicable version. | Approved but unpublished result can be issued by authorized office, not student portal; new publish does not modify old PDF. | G03,G04,G05 |
| MS-D01 | Document issue and snapshot | Approved result only, office permission independent from portal publication; pinned result/student/school/template/signatory metadata. Unique school-scoped immutable number allocated only at issue; M04 existing number/template service if approved; else number policy remains gate. Atomic selected bulk and idempotent issue. | Branding changed after issue leaves old snapshot/bytes unchanged; duplicate retry same number. | G05 |
| MS-D02 | Artifact and replacement | Render private artifact after issue commit; checksum; retry same snapshot and issue no; do not claim ready while render failed. Reissue new record, reason, old status/lineage; same-byte reprint preferred. Recheck authorization at every download; no public URL. | Failed PDF then retry -> same issue number; revoked actor denied old file. | G05,G08 |

## Final review boundary
Owner approval required for batch; independent semantic parity not proven. 00.06 physical schema and 00.07 permission/test verification outstanding. Canonical data sources, history and original UI preserved. No new feature outside master.

## R2 final review reconciliation

All 16 existing functions retain IDs and now have action-specific output IDs and selected control mappings in Steps 04–05. MS-D01, MS-D02: Office issue from exact approved result may precede publication; student access requires source published and artifact permitted. Pin student enrollment at result date, school branding, authorized signatory effective date, template version and result fields. Preview never allocates numbers. Atomic issue uses canonical school document-number service, stable operation key and payload fingerprint; retry same request returns same issue. Render after commit; checksum and private file required for READY. Failed rendering cannot imply ready. Reprint same bytes; reissue new record and supersession reason, retain historical snapshot. No silent mutation when branding/result changes.

See Steps 06–09 for proposed decision enforcement, canonical integration, logical constraints, and critical dialog placement. All R1 planned tests remain unexecuted as application tests. No approval on behalf of owner; independent semantic review, physical database, permission registry, exact event names and full visual verification remain pending.
