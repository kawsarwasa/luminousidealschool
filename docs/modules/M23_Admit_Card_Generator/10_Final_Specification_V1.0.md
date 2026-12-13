> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M23-10 — Admit Card Generator: Final Specification V1.0 DRAFT

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Scope and status
17 functions, 4 pages, 21 candidate fields/controls, 4 page-level output projections, 20 rules, 20 planned tests, 3 proposed contracts, 3 owned tables, 8 dialog candidates. No runtime verification.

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
preview → issued/render pending → ready or failed → stale impact → superseded/revoked; reissue new record.

## Functions
| Function | Label | Page | Action | Owner | Acceptance outcome |
| --- | --- | --- | --- | --- | --- |
| AD-F-001 | List eligible candidates | AD-P-01 | read_eligible | M23 issue service | M20 eligibility and published schedule only |
| AD-F-002 | Select candidate | AD-P-01 | select_candidate | M23 issue service | Exact candidate and exam roll |
| AD-F-003 | Select bulk candidates | AD-P-01 | select_bulk | M23 issue service | Authorized roster and explicit selection |
| AD-F-004 | Choose approved template | AD-P-02 | select_template | M23 preview with M04 | Pin version and document type |
| AD-F-005 | Resolve authorized signatory | AD-P-02 | select_signatory | M23 preview with M04 | Effective date and permission |
| AD-F-006 | Set instructions and schedule inclusion | AD-P-02 | configure | M23 preview with M04 | Authorized instructions and pinned schedule, no fabricated timing |
| AD-F-007 | Preview admit card | AD-P-02 | preview | M23 preview with M04 | Name/photo/exam roll and schedule match source |
| AD-F-008 | Validate issue readiness | AD-P-02 | validate | M23 preview with M04 | Ineligible or stale schedule blocks issue |
| AD-F-009 | Issue individual card | AD-P-03 | issue | M23 issue service | Unique document number and immutable candidate/schedule snapshot |
| AD-F-010 | Issue bulk cards | AD-P-03 | bulk_issue | M23 issue service | Validate entire selected set, idempotent issuance |
| AD-F-011 | Render and retry PDF | AD-P-03 | render | M23 issue service | Retry same pinned issue, no duplicate |
| AD-F-012 | Download or print | AD-P-03 | download | M23 issue service | Private file authorization |
| AD-F-013 | View issue history | AD-P-04 | read_history | M23 revision service | Authorized candidate list only |
| AD-F-014 | Detect schedule correction | AD-P-04 | inspect_impact | M23 revision service | Old artifact remains unchanged and affected cards flagged |
| AD-F-015 | Request authorized reissue | AD-P-04 | request_revision | M23 revision service | Original issue and reason required |
| AD-F-016 | Supersede or revoke previous card | AD-P-04 | revise | M23 revision service | Explicit new issue and old status history |
| AD-F-017 | Serve student portal | AD-P-04 | portal_download | M23 revision service | Own eligible card and published schedule policy |

## Proposed decisions
| Decision | Topic | Resolution | Acceptance fixture | Gap |
| --- | --- | --- | --- | --- |
| EX-D01 | Exam context and schedule version | M20 owns exact exam_subject/year/class/medium/group, approved syllabus combination, duration, marks and rule references. Publish only complete schedule. Corrections create immutable revision with explicit effective status; date/time [start,end), local school calendar; same candidate, room, teacher cannot overlap. Missing exact context blocks paper generation. | 09:00–10:00 and 10:00–11:00 pass; overlapping 09:45 rejected. Changed syllabus blocks stale paper approval. | G01,G02 |
| MS-D02 | Artifact and replacement | Render private artifact after issue commit; checksum; retry same snapshot and issue no; do not claim ready while render failed. Reissue new record, reason, old status/lineage; same-byte reprint preferred. Recheck authorization at every download; no public URL. | Failed PDF then retry -> same issue number; revoked actor denied old file. | G05,G08 |
| AD-D01 | Eligible candidate and schedule | Issue only eligible candidate with exact published current schedule, approved template and signatory. Pin photo/roll/instructions/date; no dummy photo. Schedule correction detects affected cards, explicitly supersede/revoke/reissue; no overwrite. | Ineligible candidate denied; corrected schedule marks prior card stale until controlled replacement. | G01,G05 |

## Final review boundary
Owner approval required for batch; independent semantic parity not proven. 00.06 physical schema and 00.07 permission/test verification outstanding. Canonical data sources, history and original UI preserved. No new feature outside master.

## R2 final review reconciliation

All 17 existing functions retain IDs and now have action-specific output IDs and selected control mappings in Steps 04–05. AD-D01, MS-D02: Candidate must be eligible in M20 and exact applicable published schedule known. Schedule display toggle hides print detail only; schedule snapshot still required. Validate photo per approved template; no dummy. Correction flags affected issue stale; do not silently serve a stale card as current, authorized office may inspect history; new issue pins corrected schedule and old record superseded/revoked without overwrite. Canonical document numbering and private artifact retry follow M22 shared pattern.

See Steps 06–09 for proposed decision enforcement, canonical integration, logical constraints, and critical dialog placement. All R1 planned tests remain unexecuted as application tests. No approval on behalf of owner; independent semantic review, physical database, permission registry, exact event names and full visual verification remain pending.
