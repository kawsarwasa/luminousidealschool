> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M20-01 — Function List | Examination Management

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

## Scope and dependencies

Dependencies: M04,M05,M06,M07,M12,M13,M18,M19. Master table inventory: `exam_types,exams,exam_classes,exam_subjects,exam_rule_profiles,exam_components,exam_schedules,exam_candidates,candidate_subjects,exam_duties,exam_paper_assignments,marks,marks_import_batches,marks_approvals,marks_change_history`. Exact table ownership and per-column mapping are subject to Step 08. Shared sources never duplicated.

## Function register

| Function ID | Function | Page ID | Proposed action | Owner/service | Validation or expected outcome |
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

## Boundaries

Every action requires M05 server-side authorization, school scope and applicable object scope. Proposed action labels are not fixed role names or accepted permission IDs. Read actions cannot mutate domain records; writes require authoritative service, concurrency validation and audit. Error, empty, unauthorized and dependency-unavailable states are explicit. Missing institutional policy blocks dependent operations rather than inventing default values. No online exams, RFID, attendance, fees, guardian portal, AI question generation or new module.
