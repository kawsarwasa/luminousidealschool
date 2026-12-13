> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M20-07 — Examination Management: Module Integration

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Source ownership
M04 academic_years/grading_scale_versions; M05 users/media_files/audit/approval; M06 student_enrollments/student_subjects; M07 teachers/assignments; M12 classes/class_sections/subjects/classrooms; M13 exam_syllabuses; M18 question_papers; M24 seat_plan_rooms.

| Contract ID | Provider | Consumer | Operation | Request | Response | Failure |
| --- | --- | --- | --- | --- | --- | --- |
| EX-INT-01 | M20 | M18,M19 | Exam subject context | exam_subject_id, actor scope, expected revision | year/class/medium/group, full marks, duration, chosen M13 syllabus and approval status | Missing, stale, mismatched or denied -> no paper creation |
| EX-INT-02 | M18 | M20 | Approved paper assignment | paper_id, exam_subject_id, expected revision | approved version, exact exam scope and checksum reference | Unapproved or wrong scope denied; no answer key returned |
| EX-INT-03 | M06,M12 | M20 | Eligible historical roster | year/class/medium/group, policy revision | enrollment IDs and subjects, eligibility evidence | Missing policy or mismatched scope blocks |
| EX-INT-04 | M20 | M21 | Approved marks snapshot | exam class, approval IDs, expected hash | canonical immutable component records, rule references, status and hash | Missing, stale or unapproved snapshot blocks result |
| EX-INT-05 | M07,M05 | M20,M26 | Teacher scope | actor, action, exam subject/class, effective date | authorized assignment and action grant | Expired/inactive/other subject forbidden |
| EX-INT-06 | M20 | M23 | Admit candidate context | candidate_id, expected schedule revision | eligible roster, roll, historical enrollment, exact published schedule | Ineligible or stale schedule blocks issue |
| EX-INT-07 | M20,M12 | M24 | Session and layout resources | exam, schedule IDs/revisions, rooms | eligible union, real intervals, capacity and available rooms | Invalid session or overlapping room blocks |
| EX-INT-08 | M17,M18,M19,M20,M09 | M26 | Owner-service commands | actor and owner form IDs, exact scope, expected revision, operation key | authoritative validation/result receipt | No duplicate write or bypass; error from owner |

## Shared request and response
Proposed logical envelope: school/actor from authenticated context, operation, resource IDs, expected revision/hash, correlation and idempotency key for commands. Response: status, permitted payload, source revision, receipt, validation issues. Canonical names/envelope must reconcile accepted M04/M05/M06 event register in 00.07; these are not approved event names. Read-only operations never emit write events. Proposed domain change notification in transaction outbox, deduplicated by event identity and version; no delivery assumed.

## Permission/action register
| Function | Action (proposed label) | Owner | Scope |
| --- | --- | --- | --- |
| EX-F-001 | manage_type | M20 exam setup | Unique school type and referenced type archive only |
| EX-F-002 | create | M20 exam setup | Require year and date range, valid authorized academic scope |
| EX-F-003 | map_scope | M20 exam setup | Reuse M12 combinations and pin scope |
| EX-F-004 | configure_rules | M20 exam setup | Component maxima sum exactly to full marks and approved grading/pass versions |
| EX-F-005 | link_syllabus | M20 exam setup | Pin exact M13 syllabus subject and year |
| EX-F-006 | read_context | M20 exam setup | Return authorized exact exam subject, duration, marks, syllabus and revision to M18/M19 |
| EX-F-007 | edit_schedule | M20 scheduling | Validate real date/time interval and participant/resource overlap |
| EX-F-008 | generate_schedule | M20 scheduling | Require explicit constraints and report unresolved or infeasible without publication |
| EX-F-009 | validate_schedule | M20 scheduling | Detect candidate, room and duty clashes |
| EX-F-010 | publish_schedule | M20 scheduling | Approval and immutable revision, only valid complete schedule |
| EX-F-011 | revise_schedule | M20 scheduling | New revision and identify affected admit cards/seat plans |
| EX-F-012 | preview_candidates | M20 candidate service with M06 | Use historical enrollment and configured eligibility |
| EX-F-013 | create_candidates | M20 candidate service with M06 | Atomic idempotent creation without duplicate candidate |
| EX-F-014 | assign_roll | M20 candidate service with M06 | Unique exam roll in approved exam scope |
| EX-F-015 | map_subjects | M20 candidate service with M06 | Use M06/M12 subject enrollment and exact exam subjects |
| EX-F-016 | review_eligibility | M20 candidate service with M06 | Reasoned revision, preserve historical records |
| EX-F-017 | assign_paper | M20 paper and duty service with M18/M07 | Pin approved matching paper and exact version, no answer-key leakage |
| EX-F-018 | assign_room | M20 paper and duty service with M18/M07 | Authorized M12 classroom and capacity |
| EX-F-019 | assign_duty | M20 paper and duty service with M18/M07 | Eligible staff, no real-time overlap |
| EX-F-020 | read | M20 paper and duty service with M18/M07 | Scoped lists and confidential link permission |
| EX-F-021 | enter_marks | M20 marks service | Authorized assigned teacher, Decimal 0..component max |
| EX-F-022 | bulk_marks | M20 marks service | Validate every row with stable candidate and component identity |
| EX-F-023 | import_marks | M20 marks service | Preview errors, reject invalid selected batch, idempotent confirm |
| EX-F-024 | set_status | M20 marks service | Absent, missing, withheld and numeric zero remain distinct |
| EX-F-025 | read_progress | M20 marks service | Required component completeness without counting missing as zero |
| EX-F-026 | verify | M20 approval service | Check candidates, component bounds and missing required values |
| EX-F-027 | submit | M20 approval service | Pin exact revision and content fingerprint |
| EX-F-028 | review | M20 approval service | M05 policy and reviewer scope, immutable approved snapshot |
| EX-F-029 | request_correction | M20 approval service | Reason and original revision required |
| EX-F-030 | apply_correction | M20 approval service | New mark revision, audit and downstream result impact |
| EX-F-031 | read_snapshot | M20 approval service | M21 gets exact hash/version, no draft marks |
| EX-F-032 | read_reports | M20 reporting | Authorized source rows only |
| EX-F-033 | read_progress_report | M20 reporting | Counts match source snapshot and state |
| EX-F-034 | export | M20 reporting | PDF/Excel filtered and access rechecked |

## R2 owner-service contract refinement

Scope is exam_class_id + subject_id, with candidate_subject constrained to the same exam class and historical enrollment. Schedule revisions pin exact subject, local calendar date, interval and resource IDs; room/teacher/candidate overlap uses half-open intervals, not session label. On publication compare source revision and all resource reservations. Eligibility uses recorded policy and enrollment; no silent removal of referenced candidates. Marks commands accept assessed decimal in [0,full], missing/absent/withheld null by default; a school-approved absent policy may affect calculation without rewriting raw marks. Correction request stores exact old/new value/status, reason and reviewed fingerprint; apply only that approved payload. Spreadsheet preview binds file hash, parsed row identities, values, scope and expected revision; selected import all-or-nothing. Hash alone cannot reconstruct marks: persist immutable canonical records with hash and approval reference.

Shared M05/M06 event envelope is authoritative (event_id maps event_outbox.id; institution_id maps school_id; configuration_version M04 only). Reuse existing event_outbox/event_deliveries; append audit and outbox atomically with committed business mutation, dispatch after commit, deduplicate consumer effect; stale/out-of-order event re-reads current authorized source. No raw marks, names, private URLs or secrets in event payload; use authorized change reference. No new event name claimed registered. Proposed action labels below are not permission registry IDs.

| Function | Action label | Owner | Result |
| --- | --- | --- | --- |
| EX-F-001 | manage_type | M20 exam setup | EX-AO-001 |
| EX-F-002 | create | M20 exam setup | EX-AO-002 |
| EX-F-003 | map_scope | M20 exam setup | EX-AO-003 |
| EX-F-004 | configure_rules | M20 exam setup | EX-AO-004 |
| EX-F-005 | link_syllabus | M20 exam setup | EX-AO-005 |
| EX-F-006 | read_context | M20 exam setup | EX-AO-006 |
| EX-F-007 | edit_schedule | M20 scheduling | EX-AO-007 |
| EX-F-008 | generate_schedule | M20 scheduling | EX-AO-008 |
| EX-F-009 | validate_schedule | M20 scheduling | EX-AO-009 |
| EX-F-010 | publish_schedule | M20 scheduling | EX-AO-010 |
| EX-F-011 | revise_schedule | M20 scheduling | EX-AO-011 |
| EX-F-012 | preview_candidates | M20 candidate service with M06 | EX-AO-012 |
| EX-F-013 | create_candidates | M20 candidate service with M06 | EX-AO-013 |
| EX-F-014 | assign_roll | M20 candidate service with M06 | EX-AO-014 |
| EX-F-015 | map_subjects | M20 candidate service with M06 | EX-AO-015 |
| EX-F-016 | review_eligibility | M20 candidate service with M06 | EX-AO-016 |
| EX-F-017 | assign_paper | M20 paper and duty service with M18/M07 | EX-AO-017 |
| EX-F-018 | assign_room | M20 paper and duty service with M18/M07 | EX-AO-018 |
| EX-F-019 | assign_duty | M20 paper and duty service with M18/M07 | EX-AO-019 |
| EX-F-020 | read | M20 paper and duty service with M18/M07 | EX-AO-020 |
| EX-F-021 | enter_marks | M20 marks service | EX-AO-021 |
| EX-F-022 | bulk_marks | M20 marks service | EX-AO-022 |
| EX-F-023 | import_marks | M20 marks service | EX-AO-023 |
| EX-F-024 | set_status | M20 marks service | EX-AO-024 |
| EX-F-025 | read_progress | M20 marks service | EX-AO-025 |
| EX-F-026 | verify | M20 approval service | EX-AO-026 |
| EX-F-027 | submit | M20 approval service | EX-AO-027 |
| EX-F-028 | review | M20 approval service | EX-AO-028 |
| EX-F-029 | request_correction | M20 approval service | EX-AO-029 |
| EX-F-030 | apply_correction | M20 approval service | EX-AO-030 |
| EX-F-031 | read_snapshot | M20 approval service | EX-AO-031 |
| EX-F-032 | read_reports | M20 reporting | EX-AO-032 |
| EX-F-033 | read_progress_report | M20 reporting | EX-AO-033 |
| EX-F-034 | export | M20 reporting | EX-AO-034 |
