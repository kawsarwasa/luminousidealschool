> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M24-10 — Automatic Seat Plan: Final Specification V1.0 DRAFT

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Scope and status
23 functions, 5 pages, 33 candidate fields/controls, 5 page-level output projections, 26 rules, 26 planned tests, 2 proposed contracts, 8 owned tables, 16 dialog candidates. No runtime verification.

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
layout draft → approved; plan draft → validated → submitted → approved → published → superseded; job queued/running/feasible/infeasible/unknown/failed; feasible not approval.

## Functions
| Function | Label | Page | Action | Owner | Acceptance outcome |
| --- | --- | --- | --- | --- | --- |
| SP-F-001 | Create room layout version | SP-P-01 | create_layout | M24 layout with M12 | Pin M12 classroom, validate rows/benches/seat count |
| SP-F-002 | Mark unavailable seats | SP-P-01 | set_unavailable | M24 layout with M12 | Unique seat identity and no allocation to disabled seat |
| SP-F-003 | Review layout | SP-P-01 | review_layout | M24 layout with M12 | Version approved before plan use |
| SP-F-004 | Select eligible candidate set | SP-P-02 | select_candidates | M24 planning | Exact M20 exam session and candidate identities |
| SP-F-005 | Select available rooms | SP-P-02 | select_rooms | M24 planning | Actual capacity and room-time conflict checks |
| SP-F-006 | Configure mixing and allocation order | SP-P-02 | configure_rules | M24 planning | Hard/soft distinctions explicit, no invented policy |
| SP-F-007 | Record special seats | SP-P-02 | configure_special | M24 planning | Authorized candidate request and eligible seat |
| SP-F-008 | Preview capacity | SP-P-02 | preview_capacity | M24 planning | Compare eligible unique seats and candidates |
| SP-F-009 | Generate seat proposal | SP-P-03 | generate | M24 generation | Immutable input snapshot, distinct shortage and unresolved status |
| SP-F-010 | Inspect unallocated candidates | SP-P-03 | read_issues | M24 generation | Explicit reason, no invented seat |
| SP-F-011 | Lock existing seats | SP-P-03 | lock | M24 generation | Stable candidate/seat identity preserved |
| SP-F-012 | Rearrange seats | SP-P-03 | move | M24 generation | Revalidate one candidate and one seat per session |
| SP-F-013 | Regenerate | SP-P-03 | regenerate | M24 generation | Preserve locks, reject stale inputs |
| SP-F-014 | Validate plan | SP-P-03 | validate | M24 generation | No duplicates, disabled seats or room-time overlaps |
| SP-F-015 | Submit plan | SP-P-04 | submit | M24 approval | Complete valid plan and source fingerprint |
| SP-F-016 | Approve or reject plan | SP-P-04 | review | M24 approval | M05 policy and scope |
| SP-F-017 | Publish plan | SP-P-04 | publish | M24 approval | Approved current version only |
| SP-F-018 | Revise published plan | SP-P-04 | revise | M24 approval | New version, old snapshot unchanged |
| SP-F-019 | View room grid and utilization | SP-P-05 | read_grid | M24 reporting | Actual allocated/available counts |
| SP-F-020 | View candidate seat | SP-P-05 | read_seat | M24 reporting | Published own record or authorized officer |
| SP-F-021 | Produce door and bench sheets | SP-P-05 | render_sheets | M24 reporting | Pinned version |
| SP-F-022 | Produce invigilator list | SP-P-05 | render_duties | M24 reporting | Authorized M20 duties |
| SP-F-023 | Export and print | SP-P-05 | export | M24 reporting | Approved/private output per permissions |

## Proposed decisions
| Decision | Topic | Resolution | Acceptance fixture | Gap |
| --- | --- | --- | --- | --- |
| EX-D01 | Exam context and schedule version | M20 owns exact exam_subject/year/class/medium/group, approved syllabus combination, duration, marks and rule references. Publish only complete schedule. Corrections create immutable revision with explicit effective status; date/time [start,end), local school calendar; same candidate, room, teacher cannot overlap. Missing exact context blocks paper generation. | 09:00–10:00 and 10:00–11:00 pass; overlapping 09:45 rejected. Changed syllabus blocks stale paper approval. | G01,G02 |
| SP-D01 | Seat session and capacity | Use exact schedule IDs/revisions and actual interval; dedupe candidate union; one candidate/one seat per session, eligible approved layout seat; effective capacity min(available seats, M12 room capacity); check competing room/candidate time overlap across plans. | 240 candidates/240 eligible seats possible; 241/240 shortage; blocked seat excluded. | G06 |
| SP-D02 | Mixing, locks and publication | Hard constraints mandatory, separation/mixing soft only if approved rule explicitly says so; special seat minimal restricted info. Regenerate only unlocked assignments; immutable job input, no silent relaxation, unknown distinct from infeasible; independent validation before approve/publish. | Locked seat stays; incompatible locked assignments block; timeout not infeasible. | G06 |

## Final review boundary
Owner approval required for batch; independent semantic parity not proven. 00.06 physical schema and 00.07 permission/test verification outstanding. Canonical data sources, history and original UI preserved. No new feature outside master.

## R2 final review reconciliation

All 23 existing functions retain IDs and now have action-specific output IDs and selected control mappings in Steps 04–05. SP-D01, SP-D02: Session key is exact exam + approved schedule revision set, not free-text label. Proposed same session requires same date and compatible common time window; differing intervals require explicit grouping policy and actual overlap checks, not label equality. Candidate union deduplicated by candidate ID; detect same student across overlapping sessions. Available seats=min(M12 room capacity, available unique layout seats); zero and unknown distinguished. Lock fixed candidate/seat pairs; reject incompatible locks, blocked seats, overlap or capacity shortage. Solver timeout/unknown differs from proven infeasible. Proposal cannot publish until independent completeness and permission checks; approval binds full plan fingerprint. Schedule/layout changes invalidate pending plan and flag published impact for controlled revision.

See Steps 06–09 for proposed decision enforcement, canonical integration, logical constraints, and critical dialog placement. All R1 planned tests remain unexecuted as application tests. No approval on behalf of owner; independent semantic review, physical database, permission registry, exact event names and full visual verification remain pending.
