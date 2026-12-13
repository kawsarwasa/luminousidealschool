> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M20-10 — Examination Management: Final Specification V1.0 DRAFT

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Scope and status
34 functions, 7 pages, 61 candidate fields/controls, 7 page-level output projections, 42 rules, 42 planned tests, 8 proposed contracts, 15 owned tables, 26 dialog candidates. No runtime verification.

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
exam draft → scoped → schedule approved/published; candidate pending → eligible/ineligible; marks draft → submitted → approved/rejected; correction new approved snapshot (proposed names, no implicit transitions).

## Functions
| Function | Label | Page | Action | Owner | Acceptance outcome |
| --- | --- | --- | --- | --- | --- |
| EX-F-001 | Manage exam types | EX-P-01 | manage_type | M20 exam setup | Unique school type and referenced type archive only |
| EX-F-002 | Create exam draft | EX-P-01 | create | M20 exam setup | Require year and date range, valid authorized academic scope |
| EX-F-003 | Map classes and subjects | EX-P-01 | map_scope | M20 exam setup | Reuse M12 combinations and pin scope |
| EX-F-004 | Configure components and rules | EX-P-01 | configure_rules | M20 exam setup | Component maxima sum exactly to full marks and approved grading/pass versions |
| EX-F-005 | Link syllabus | EX-P-01 | link_syllabus | M20 exam setup | Pin exact M13 syllabus subject and year |
| EX-F-006 | Expose exam subject context | EX-P-01 | read_context | M20 exam setup | Return authorized exact exam subject, duration, marks, syllabus and revision to M18/M19 |
| EX-F-007 | Edit manual schedule | EX-P-02 | edit_schedule | M20 scheduling | Validate real date/time interval and participant/resource overlap |
| EX-F-008 | Generate schedule proposal | EX-P-02 | generate_schedule | M20 scheduling | Require explicit constraints and report unresolved or infeasible without publication |
| EX-F-009 | Validate timetable | EX-P-02 | validate_schedule | M20 scheduling | Detect candidate, room and duty clashes |
| EX-F-010 | Publish approved timetable | EX-P-02 | publish_schedule | M20 scheduling | Approval and immutable revision, only valid complete schedule |
| EX-F-011 | Correct schedule | EX-P-02 | revise_schedule | M20 scheduling | New revision and identify affected admit cards/seat plans |
| EX-F-012 | Preview eligible candidates | EX-P-03 | preview_candidates | M20 candidate service with M06 | Use historical enrollment and configured eligibility |
| EX-F-013 | Create candidate roster | EX-P-03 | create_candidates | M20 candidate service with M06 | Atomic idempotent creation without duplicate candidate |
| EX-F-014 | Assign exam rolls | EX-P-03 | assign_roll | M20 candidate service with M06 | Unique exam roll in approved exam scope |
| EX-F-015 | Map candidate subjects | EX-P-03 | map_subjects | M20 candidate service with M06 | Use M06/M12 subject enrollment and exact exam subjects |
| EX-F-016 | Review eligibility changes | EX-P-03 | review_eligibility | M20 candidate service with M06 | Reasoned revision, preserve historical records |
| EX-F-017 | Assign approved paper | EX-P-04 | assign_paper | M20 paper and duty service with M18/M07 | Pin approved matching paper and exact version, no answer-key leakage |
| EX-F-018 | Allocate rooms | EX-P-04 | assign_room | M20 paper and duty service with M18/M07 | Authorized M12 classroom and capacity |
| EX-F-019 | Assign examination duties | EX-P-04 | assign_duty | M20 paper and duty service with M18/M07 | Eligible staff, no real-time overlap |
| EX-F-020 | View duty and paper status | EX-P-04 | read | M20 paper and duty service with M18/M07 | Scoped lists and confidential link permission |
| EX-F-021 | Enter individual marks | EX-P-05 | enter_marks | M20 marks service | Authorized assigned teacher, Decimal 0..component max |
| EX-F-022 | Enter bulk marks | EX-P-05 | bulk_marks | M20 marks service | Validate every row with stable candidate and component identity |
| EX-F-023 | Import marks spreadsheet | EX-P-05 | import_marks | M20 marks service | Preview errors, reject invalid selected batch, idempotent confirm |
| EX-F-024 | Set assessment status | EX-P-05 | set_status | M20 marks service | Absent, missing, withheld and numeric zero remain distinct |
| EX-F-025 | Save and inspect progress | EX-P-05 | read_progress | M20 marks service | Required component completeness without counting missing as zero |
| EX-F-026 | Verify marks batch | EX-P-06 | verify | M20 approval service | Check candidates, component bounds and missing required values |
| EX-F-027 | Submit marks for approval | EX-P-06 | submit | M20 approval service | Pin exact revision and content fingerprint |
| EX-F-028 | Approve or reject marks | EX-P-06 | review | M20 approval service | M05 policy and reviewer scope, immutable approved snapshot |
| EX-F-029 | Request marks correction | EX-P-06 | request_correction | M20 approval service | Reason and original revision required |
| EX-F-030 | Apply approved correction | EX-P-06 | apply_correction | M20 approval service | New mark revision, audit and downstream result impact |
| EX-F-031 | Expose approved marks snapshot | EX-P-06 | read_snapshot | M20 approval service | M21 gets exact hash/version, no draft marks |
| EX-F-032 | View schedule and candidate reports | EX-P-07 | read_reports | M20 reporting | Authorized source rows only |
| EX-F-033 | View marks and correction progress | EX-P-07 | read_progress_report | M20 reporting | Counts match source snapshot and state |
| EX-F-034 | Export permitted reports | EX-P-07 | export | M20 reporting | PDF/Excel filtered and access rechecked |

## Proposed decisions
| Decision | Topic | Resolution | Acceptance fixture | Gap |
| --- | --- | --- | --- | --- |
| EX-D01 | Exam context and schedule version | M20 owns exact exam_subject/year/class/medium/group, approved syllabus combination, duration, marks and rule references. Publish only complete schedule. Corrections create immutable revision with explicit effective status; date/time [start,end), local school calendar; same candidate, room, teacher cannot overlap. Missing exact context blocks paper generation. | 09:00–10:00 and 10:00–11:00 pass; overlapping 09:45 rejected. Changed syllabus blocks stale paper approval. | G01,G02 |
| EX-D02 | Candidate identity and roll | One candidate per exam_class and source enrollment; roll unique within exam_class, text not numeric. Same historical enrollment and subject mapping. Eligibility changes require explicit review, no deletion of candidate with references. | Duplicate roll in same exam_class rejected; same roll in different exam_class permitted if approved scope. | G01 |
| EX-D03 | Marks state and approval fingerprint | Use Decimal(8,2); numeric zero is valid assessed mark; missing, absent, withheld distinct, no silent coercion. Required component statuses follow approved rule. Canonical sorted snapshot of exact candidate/subject/component IDs, values, statuses and rule versions, hash SHA-256; approval and result readiness tied to it. | Missing value remains null; 0 assessed remains numeric zero; >full rejected; changed mark invalidates pending result. | G03 |
| EX-D04 | Import and correction | Preview exact scoped spreadsheet rows, reject unknown IDs, duplicates and invalid marks; no formula execution; selected batch atomic. Correction after approval requires reason, authorized reviewer, new snapshot and impact notice; old result remains historical. | One invalid row prevents selected import; retry same operation produces no new changes; stale correction rejected. | G03,G08 |
| RP-D01 | Rule profile and decimal arithmetic | No inferred GPA/pass policy. Required approved profile includes component thresholds, optional policy, weights, rounding stage and mode; Decimal end-to-end, intermediate precision sufficient; persisted scale per Master; no automatic rounding to pass boundary. | Synthetic 40+60 max and 30+45 obtained -> 75/100=75%; grade requires configured scale; absent profile blocks. | G04 |
| RP-D02 | Incomplete and aggregate semantics | Required missing blocks final result publication; absent/withheld obey explicit approved rule and distinct output labels. Optional and weighted calculations use approved profile only. Distribution denominator explicitly count eligible evaluated records; excluded counts displayed; zero denominator N/A. | 3 eligible, 2 evaluated, one missing: show 2 evaluated/1 missing, no final publication for affected required scope. | G04 |
| AD-D01 | Eligible candidate and schedule | Issue only eligible candidate with exact published current schedule, approved template and signatory. Pin photo/roll/instructions/date; no dummy photo. Schedule correction detects affected cards, explicitly supersede/revoke/reissue; no overwrite. | Ineligible candidate denied; corrected schedule marks prior card stale until controlled replacement. | G01,G05 |
| SP-D01 | Seat session and capacity | Use exact schedule IDs/revisions and actual interval; dedupe candidate union; one candidate/one seat per session, eligible approved layout seat; effective capacity min(available seats, M12 room capacity); check competing room/candidate time overlap across plans. | 240 candidates/240 eligible seats possible; 241/240 shortage; blocked seat excluded. | G06 |

## Final review boundary
Owner approval required for batch; independent semantic parity not proven. 00.06 physical schema and 00.07 permission/test verification outstanding. Canonical data sources, history and original UI preserved. No new feature outside master.

## R2 final review reconciliation

All 34 existing functions retain IDs and now have action-specific output IDs and selected control mappings in Steps 04–05. EX-D01, EX-D02, EX-D03, EX-D04: Scope is exam_class_id + subject_id, with candidate_subject constrained to the same exam class and historical enrollment. Schedule revisions pin exact subject, local calendar date, interval and resource IDs; room/teacher/candidate overlap uses half-open intervals, not session label. On publication compare source revision and all resource reservations. Eligibility uses recorded policy and enrollment; no silent removal of referenced candidates. Marks commands accept assessed decimal in [0,full], missing/absent/withheld null by default; a school-approved absent policy may affect calculation without rewriting raw marks. Correction request stores exact old/new value/status, reason and reviewed fingerprint; apply only that approved payload. Spreadsheet preview binds file hash, parsed row identities, values, scope and expected revision; selected import all-or-nothing. Hash alone cannot reconstruct marks: persist immutable canonical records with hash and approval reference.

See Steps 06–09 for proposed decision enforcement, canonical integration, logical constraints, and critical dialog placement. All R1 planned tests remain unexecuted as application tests. No approval on behalf of owner; independent semantic review, physical database, permission registry, exact event names and full visual verification remain pending.
