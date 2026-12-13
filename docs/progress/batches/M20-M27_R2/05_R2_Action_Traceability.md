# R2 action-level traceability (proposal)

Supersedes R1 broad page candidate mapping for individual actions; R1 IDs unchanged. Source context and permission IDs require implementation reconciliation.

| Module | Function | Page | Action | Controls | Auto | Action output | Payload | R1 output group | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M20 | EX-F-001 | EX-P-01 | manage_type | EX-IN-001 | — | EX-AO-001 | Exam type ID, name, lifecycle and reference warning | EX-OUT-001 | M20 exam setup |
| M20 | EX-F-002 | EX-P-01 | create | EX-IN-002, EX-IN-003, EX-IN-004, EX-IN-005, EX-IN-006 | — | EX-AO-002 | Draft exam ID, dates, status | EX-OUT-001 | M20 exam setup |
| M20 | EX-F-003 | EX-P-01 | map_scope | EX-IN-003, EX-IN-007, EX-IN-008, EX-IN-009, EX-IN-010 | — | EX-AO-003 | Exam class and subject IDs, rejected combinations | EX-OUT-001 | M20 exam setup |
| M20 | EX-F-004 | EX-P-01 | configure_rules | EX-IN-011, EX-IN-012, EX-IN-013, EX-IN-014, EX-IN-015, EX-IN-016, EX-IN-017, EX-IN-019, EX-IN-020 | — | EX-AO-004 | Component total, full marks, pinned rules and duration | EX-OUT-001 | M20 exam setup |
| M20 | EX-F-005 | EX-P-01 | link_syllabus | EX-IN-018 | — | EX-AO-005 | Exact syllabus link or mismatch issue | EX-OUT-001 | M20 exam setup |
| M20 | EX-F-006 | EX-P-01 | read_context | EX-IN-021 | — | EX-AO-006 | Scoped exam subject context and revision (no question content) | EX-OUT-001 | M20 exam setup |
| M20 | EX-F-007 | EX-P-02 | edit_schedule | EX-IN-022, EX-IN-023, EX-IN-024, EX-IN-025, EX-IN-026, EX-IN-027 | — | EX-AO-007 | Schedule draft row and collision details | EX-OUT-002 | M20 scheduling |
| M20 | EX-F-008 | EX-P-02 | generate_schedule | EX-IN-022, EX-IN-023, EX-IN-026, EX-IN-027, EX-IN-028 | — | EX-AO-008 | Job proposal, unassigned subjects, solver status | EX-OUT-002 | M20 scheduling |
| M20 | EX-F-009 | EX-P-02 | validate_schedule | EX-IN-030 | — | EX-AO-009 | Interval conflicts by resource and schedule ID | EX-OUT-002 | M20 scheduling |
| M20 | EX-F-010 | EX-P-02 | publish_schedule | EX-IN-030 | — | EX-AO-010 | Current published timetable revision and receipt | EX-OUT-002 | M20 scheduling |
| M20 | EX-F-011 | EX-P-02 | revise_schedule | EX-IN-022, EX-IN-023, EX-IN-024, EX-IN-025, EX-IN-026, EX-IN-027, EX-IN-028, EX-IN-029 | — | EX-AO-011 | New revision and affected cards/plans | EX-OUT-002 | M20 scheduling |
| M20 | EX-F-012 | EX-P-03 | preview_candidates | EX-IN-031, EX-IN-032, EX-IN-036 | — | EX-AO-012 | Eligible enrollment preview and excluded reasons | EX-OUT-003 | M20 candidate service with M06 |
| M20 | EX-F-013 | EX-P-03 | create_candidates | EX-IN-031, EX-IN-032, EX-IN-034 | — | EX-AO-013 | Candidate IDs, created count and receipt | EX-OUT-003 | M20 candidate service with M06 |
| M20 | EX-F-014 | EX-P-03 | assign_roll | EX-IN-031, EX-IN-033 | — | EX-AO-014 | Exam roll assignments and duplicate issues | EX-OUT-003 | M20 candidate service with M06 |
| M20 | EX-F-015 | EX-P-03 | map_subjects | EX-IN-031, EX-IN-035 | — | EX-AO-015 | Candidate subject mapping and exclusions | EX-OUT-003 | M20 candidate service with M06 |
| M20 | EX-F-016 | EX-P-03 | review_eligibility | EX-IN-031, EX-IN-034 | — | EX-AO-016 | Eligibility decision, dependent-record impacts | EX-OUT-003 | M20 candidate service with M06 |
| M20 | EX-F-017 | EX-P-04 | assign_paper | EX-IN-037, EX-IN-038 | — | EX-AO-017 | Approved paper assignment reference, no key | EX-OUT-004 | M20 paper and duty service with M18/M07 |
| M20 | EX-F-018 | EX-P-04 | assign_room | EX-IN-039, EX-IN-040 | — | EX-AO-018 | Room allocation/booking conflict | EX-OUT-004 | M20 paper and duty service with M18/M07 |
| M20 | EX-F-019 | EX-P-04 | assign_duty | EX-IN-039, EX-IN-040, EX-IN-041, EX-IN-042 | — | EX-AO-019 | Duty assignment and teacher conflict | EX-OUT-004 | M20 paper and duty service with M18/M07 |
| M20 | EX-F-020 | EX-P-04 | read | EX-IN-043 | — | EX-AO-020 | Scoped duty/assignment status | EX-OUT-004 | M20 paper and duty service with M18/M07 |
| M20 | EX-F-021 | EX-P-05 | enter_marks | EX-IN-044, EX-IN-045, EX-IN-046, EX-IN-047, EX-IN-048 | — | EX-AO-021 | Saved component value/status and revision | EX-OUT-005 | M20 marks service |
| M20 | EX-F-022 | EX-P-05 | bulk_marks | EX-IN-044, EX-IN-045, EX-IN-046, EX-IN-047, EX-IN-048 | — | EX-AO-022 | Bulk row receipt and per-row validation | EX-OUT-005 | M20 marks service |
| M20 | EX-F-023 | EX-P-05 | import_marks | EX-IN-049, EX-IN-050, EX-IN-051 | — | EX-AO-023 | Import preview, errors, committed batch status | EX-OUT-005 | M20 marks service |
| M20 | EX-F-024 | EX-P-05 | set_status | EX-IN-044, EX-IN-045, EX-IN-047, EX-IN-048 | — | EX-AO-024 | Assessment status and null/zero validation | EX-OUT-005 | M20 marks service |
| M20 | EX-F-025 | EX-P-05 | read_progress | EX-IN-051 | — | EX-AO-025 | Marks entered/missing/absent/withheld counts | EX-OUT-005 | M20 marks service |
| M20 | EX-F-026 | EX-P-06 | verify | EX-IN-057 | EX-IN-052, EX-IN-056 | EX-AO-026 | Verification issues and snapshot hash | EX-OUT-006 | M20 approval service |
| M20 | EX-F-027 | EX-P-06 | submit | None; server context | EX-IN-052, EX-IN-056 | EX-AO-027 | Submitted approval request and snapshot hash | EX-OUT-006 | M20 approval service |
| M20 | EX-F-028 | EX-P-06 | review | EX-IN-053, EX-IN-054 | EX-IN-052, EX-IN-056 | EX-AO-028 | Decision and approved snapshot reference | EX-OUT-006 | M20 approval service |
| M20 | EX-F-029 | EX-P-06 | request_correction | EX-IN-055 | EX-IN-056 | EX-AO-029 | Correction request, affected records | EX-OUT-006 | M20 approval service |
| M20 | EX-F-030 | EX-P-06 | apply_correction | EX-IN-055 | EX-IN-056 | EX-AO-030 | Approved correction receipt and new revision (values from approved correction) | EX-OUT-006 | M20 approval service |
| M20 | EX-F-031 | EX-P-06 | read_snapshot | EX-IN-057 | EX-IN-052 | EX-AO-031 | Authorized approved component snapshot, hash and rule refs | EX-OUT-006 | M20 approval service |
| M20 | EX-F-032 | EX-P-07 | read_reports | EX-IN-058, EX-IN-061 | EX-IN-060 | EX-AO-032 | Schedule, candidate/roll and duty report rows | EX-OUT-007 | M20 reporting |
| M20 | EX-F-033 | EX-P-07 | read_progress_report | EX-IN-058, EX-IN-061 | EX-IN-060 | EX-AO-033 | Marks completion and correction history | EX-OUT-007 | M20 reporting |
| M20 | EX-F-034 | EX-P-07 | export | EX-IN-058, EX-IN-059, EX-IN-061 | EX-IN-060 | EX-AO-034 | Scoped PDF/Excel artifact status and reference | EX-OUT-007 | M20 reporting |
| M21 | RP-F-001 | RP-P-01 | select_snapshot | RP-IN-001, RP-IN-002 | RP-IN-003 | RP-AO-001 | Approved marks hash and matching candidate scope | RP-OUT-001 | M21 result processing |
| M21 | RP-F-002 | RP-P-01 | select_rules | RP-IN-001, RP-IN-002 | RP-IN-004 | RP-AO-002 | Pinned grading/rule profile and validation issues | RP-OUT-001 | M21 result processing |
| M21 | RP-F-003 | RP-P-01 | validate | RP-IN-001, RP-IN-002 | RP-IN-003, RP-IN-004, RP-IN-005 | RP-AO-003 | Ready/not ready with required missing components | RP-OUT-001 | M21 result processing |
| M21 | RP-F-004 | RP-P-01 | preview | RP-IN-001, RP-IN-002 | RP-IN-003, RP-IN-004, RP-IN-005 | RP-AO-004 | Preview fingerprint and eligible/excluded counts | RP-OUT-001 | M21 result processing |
| M21 | RP-F-005 | RP-P-02 | calculate_subject | RP-IN-007, RP-IN-011 | RP-IN-008, RP-IN-009, RP-IN-010 | RP-AO-005 | Subject obtained/full marks and unrounded percentage | RP-OUT-002 | M21 calculation |
| M21 | RP-F-006 | RP-P-02 | calculate_pass | RP-IN-007, RP-IN-011 | RP-IN-008, RP-IN-009, RP-IN-010 | RP-AO-006 | Component pass outcomes and failure reasons | RP-OUT-002 | M21 calculation |
| M21 | RP-F-007 | RP-P-02 | apply_optional | RP-IN-007, RP-IN-011 | RP-IN-008, RP-IN-009, RP-IN-010 | RP-AO-007 | Optional subject treatment per rule snapshot | RP-OUT-002 | M21 calculation |
| M21 | RP-F-008 | RP-P-02 | apply_weights | RP-IN-007, RP-IN-011 | RP-IN-008, RP-IN-009, RP-IN-010 | RP-AO-008 | Weighted contribution by configured assessment | RP-OUT-002 | M21 calculation |
| M21 | RP-F-009 | RP-P-02 | calculate_overall | RP-IN-007, RP-IN-011 | RP-IN-008, RP-IN-009, RP-IN-010 | RP-AO-009 | Overall GPA/status and rule version | RP-OUT-002 | M21 calculation |
| M21 | RP-F-010 | RP-P-02 | classify_status | RP-IN-007 | RP-IN-008, RP-IN-009, RP-IN-010 | RP-AO-010 | Missing/absent/withheld classification and blockers | RP-OUT-002 | M21 calculation |
| M21 | RP-F-011 | RP-P-02 | read_issues | RP-IN-007, RP-IN-012 | — | RP-AO-011 | Calculation issues with source references | RP-OUT-002 | M21 calculation |
| M21 | RP-F-012 | RP-P-03 | read_individual | RP-IN-013, RP-IN-015 | — | RP-AO-012 | Individual subject results and total/GPA/status | RP-OUT-003 | M21 reporting |
| M21 | RP-F-013 | RP-P-03 | read_tabulation | RP-IN-013, RP-IN-014, RP-IN-018 | — | RP-AO-013 | Class tabulation with candidate rows | RP-OUT-003 | M21 reporting |
| M21 | RP-F-014 | RP-P-03 | read_distribution | RP-IN-013, RP-IN-014, RP-IN-018 | — | RP-AO-014 | Grade/GPA distribution with denominator/exclusions | RP-OUT-003 | M21 reporting |
| M21 | RP-F-015 | RP-P-03 | calculate_merit | RP-IN-013 | RP-IN-017 | RP-AO-015 | Rank or disabled reason; tie policy version | RP-OUT-003 | M21 reporting |
| M21 | RP-F-016 | RP-P-03 | export | RP-IN-013, RP-IN-014, RP-IN-016, RP-IN-018 | — | RP-AO-016 | Private tabulation artifact and filters | RP-OUT-003 | M21 reporting |
| M21 | RP-F-017 | RP-P-04 | submit | RP-IN-019 | — | RP-AO-017 | Submitted result batch and frozen source hash | RP-OUT-004 | M21 approval and publication |
| M21 | RP-F-018 | RP-P-04 | review | RP-IN-019, RP-IN-020, RP-IN-021 | — | RP-AO-018 | Approval decision and batch revision | RP-OUT-004 | M21 approval and publication |
| M21 | RP-F-019 | RP-P-04 | publish | RP-IN-019, RP-IN-022 | — | RP-AO-019 | Published version IDs and effective publication receipt | RP-OUT-004 | M21 approval and publication |
| M21 | RP-F-020 | RP-P-04 | read_status | RP-IN-023 | — | RP-AO-020 | Publication and revision state | RP-OUT-004 | M21 approval and publication |
| M21 | RP-F-021 | RP-P-05 | inspect_impact | RP-IN-024, RP-IN-028 | RP-IN-027 | RP-AO-021 | Affected result and document/promotion dependencies | RP-OUT-005 | M21 revision service |
| M21 | RP-F-022 | RP-P-05 | request_revision | RP-IN-024, RP-IN-026 | RP-IN-027 | RP-AO-022 | Revision request and reason | RP-OUT-005 | M21 revision service |
| M21 | RP-F-023 | RP-P-05 | reprocess | RP-IN-024, RP-IN-026 | RP-IN-027 | RP-AO-023 | New draft result version and fresh calculation issues | RP-OUT-005 | M21 revision service |
| M21 | RP-F-024 | RP-P-05 | supersede | RP-IN-024, RP-IN-026 | RP-IN-025, RP-IN-027 | RP-AO-024 | Approved supersession and atomic current pointer | RP-OUT-005 | M21 revision service |
| M21 | RP-F-025 | RP-P-05 | read_result | RP-IN-024, RP-IN-028 | — | RP-AO-025 | Authorized exact version; not found/denied otherwise | RP-OUT-005 | M21 revision service |
| M22 | MS-F-001 | MS-P-01 | read_eligible | MS-IN-001, MS-IN-004 | — | MS-AO-001 | Eligible approved result list and source versions | MS-OUT-001 | M22 issue service |
| M22 | MS-F-002 | MS-P-01 | select_student | MS-IN-001, MS-IN-002, MS-IN-003 | — | MS-AO-002 | One selected eligible result | MS-OUT-001 | M22 issue service |
| M22 | MS-F-003 | MS-P-01 | select_bulk | MS-IN-001, MS-IN-002, MS-IN-003, MS-IN-004 | — | MS-AO-003 | Selected result IDs and ineligible exceptions | MS-OUT-001 | M22 issue service |
| M22 | MS-F-004 | MS-P-02 | select_template | MS-IN-005, MS-IN-006, MS-IN-007 | — | MS-AO-004 | Template version, language and effective issue date | MS-OUT-002 | M22 preview with M04 |
| M22 | MS-F-005 | MS-P-02 | select_signature | MS-IN-007, MS-IN-008 | — | MS-AO-005 | Authorized signatory reference or missing authority | MS-OUT-002 | M22 preview with M04 |
| M22 | MS-F-006 | MS-P-02 | preview | MS-IN-005, MS-IN-006, MS-IN-007, MS-IN-008, MS-IN-009 | — | MS-AO-006 | Preview fields and fingerprint; no issue number | MS-OUT-002 | M22 preview with M04 |
| M22 | MS-F-007 | MS-P-02 | validate | MS-IN-005, MS-IN-006, MS-IN-007, MS-IN-008, MS-IN-009 | — | MS-AO-007 | Ready/not ready and missing snapshot fields | MS-OUT-002 | M22 preview with M04 |
| M22 | MS-F-008 | MS-P-03 | issue | MS-IN-012 | MS-IN-011 | MS-AO-008 | Single issue record, number, render pending state | MS-OUT-003 | M22 issue service |
| M22 | MS-F-009 | MS-P-03 | bulk_issue | MS-IN-012 | MS-IN-011 | MS-AO-009 | Atomic selected issue IDs and render statuses | MS-OUT-003 | M22 issue service |
| M22 | MS-F-010 | MS-P-03 | render | None; server context | MS-IN-013, MS-IN-014 | MS-AO-010 | Private artifact checksum or render error | MS-OUT-003 | M22 issue service |
| M22 | MS-F-011 | MS-P-03 | retry_render | MS-IN-015 | MS-IN-013, MS-IN-014 | MS-AO-011 | Same issue and artifact retry outcome | MS-OUT-003 | M22 issue service |
| M22 | MS-F-012 | MS-P-03 | download | None; server context | MS-IN-013, MS-IN-014 | MS-AO-012 | Authorized artifact bytes/print status | MS-OUT-003 | M22 issue service |
| M22 | MS-F-013 | MS-P-04 | read_history | MS-IN-017, MS-IN-021 | MS-IN-020 | MS-AO-013 | Issue history with superseded state | MS-OUT-004 | M22 revision service |
| M22 | MS-F-014 | MS-P-04 | request_revision | MS-IN-017, MS-IN-018, MS-IN-019 | — | MS-AO-014 | Reissue request and dependency impact | MS-OUT-004 | M22 revision service |
| M22 | MS-F-015 | MS-P-04 | revise | MS-IN-017, MS-IN-018, MS-IN-019 | — | MS-AO-015 | New issue number, old lineage retained | MS-OUT-004 | M22 revision service |
| M22 | MS-F-016 | MS-P-04 | portal_download | MS-IN-017 | MS-IN-020 | MS-AO-016 | Own published current permitted PDF or denial | MS-OUT-004 | M22 revision service |
| M23 | AD-F-001 | AD-P-01 | read_eligible | AD-IN-001, AD-IN-004 | — | AD-AO-001 | Eligible candidate rows and published schedule revision | AD-OUT-001 | M23 issue service |
| M23 | AD-F-002 | AD-P-01 | select_candidate | AD-IN-001, AD-IN-002 | AD-IN-003 | AD-AO-002 | One selected candidate and current schedule | AD-OUT-001 | M23 issue service |
| M23 | AD-F-003 | AD-P-01 | select_bulk | AD-IN-001, AD-IN-002, AD-IN-004 | AD-IN-003 | AD-AO-003 | Selected eligible candidates, exclusion reasons | AD-OUT-001 | M23 issue service |
| M23 | AD-F-004 | AD-P-02 | select_template | AD-IN-005, AD-IN-006, AD-IN-007 | — | AD-AO-004 | Approved template and issue date | AD-OUT-002 | M23 preview with M04 |
| M23 | AD-F-005 | AD-P-02 | select_signatory | AD-IN-007, AD-IN-008 | — | AD-AO-005 | Authorized signatory reference | AD-OUT-002 | M23 preview with M04 |
| M23 | AD-F-006 | AD-P-02 | configure | AD-IN-009, AD-IN-010 | — | AD-AO-006 | Instructions and schedule-display setting | AD-OUT-002 | M23 preview with M04 |
| M23 | AD-F-007 | AD-P-02 | preview | AD-IN-005, AD-IN-006, AD-IN-007, AD-IN-008, AD-IN-009, AD-IN-010 | — | AD-AO-007 | Preview pinned candidate/schedule/branding; no number | AD-OUT-002 | M23 preview with M04 |
| M23 | AD-F-008 | AD-P-02 | validate | AD-IN-005, AD-IN-006, AD-IN-007, AD-IN-008, AD-IN-009, AD-IN-010 | — | AD-AO-008 | Readiness and stale/missing context warnings | AD-OUT-002 | M23 preview with M04 |
| M23 | AD-F-009 | AD-P-03 | issue | AD-IN-012 | — | AD-AO-009 | Single issue record, document number, render state | AD-OUT-003 | M23 issue service |
| M23 | AD-F-010 | AD-P-03 | bulk_issue | AD-IN-012 | — | AD-AO-010 | Atomic selected card records and render states | AD-OUT-003 | M23 issue service |
| M23 | AD-F-011 | AD-P-03 | render | AD-IN-015 | AD-IN-013, AD-IN-014 | AD-AO-011 | PDF checksum/ready state or retryable failure | AD-OUT-003 | M23 issue service |
| M23 | AD-F-012 | AD-P-03 | download | None; server context | AD-IN-013, AD-IN-014 | AD-AO-012 | Authorized print/download artifact | AD-OUT-003 | M23 issue service |
| M23 | AD-F-013 | AD-P-04 | read_history | AD-IN-017, AD-IN-021 | AD-IN-020 | AD-AO-013 | Issue register, current/stale/revoked status | AD-OUT-004 | M23 revision service |
| M23 | AD-F-014 | AD-P-04 | inspect_impact | AD-IN-017 | AD-IN-019 | AD-AO-014 | Affected card references after schedule change | AD-OUT-004 | M23 revision service |
| M23 | AD-F-015 | AD-P-04 | request_revision | AD-IN-017, AD-IN-018 | AD-IN-019 | AD-AO-015 | Authorized reissue request and reason | AD-OUT-004 | M23 revision service |
| M23 | AD-F-016 | AD-P-04 | revise | AD-IN-017, AD-IN-018 | AD-IN-019 | AD-AO-016 | Replacement issue and prior superseded/revoked status | AD-OUT-004 | M23 revision service |
| M23 | AD-F-017 | AD-P-04 | portal_download | AD-IN-017 | AD-IN-020 | AD-AO-017 | Own current eligible card artifact or denial | AD-OUT-004 | M23 revision service |
| M24 | SP-F-001 | SP-P-01 | create_layout | SP-IN-001, SP-IN-002, SP-IN-003, SP-IN-004, SP-IN-005 | — | SP-AO-001 | Draft room layout and unique seat coordinates | SP-OUT-001 | M24 layout with M12 |
| M24 | SP-F-002 | SP-P-01 | set_unavailable | SP-IN-001, SP-IN-005, SP-IN-006 | — | SP-AO-002 | Availability revision; affected assignments warning | SP-OUT-001 | M24 layout with M12 |
| M24 | SP-F-003 | SP-P-01 | review_layout | SP-IN-001, SP-IN-007 | — | SP-AO-003 | Approved/rejected layout revision and issue list | SP-OUT-001 | M24 layout with M12 |
| M24 | SP-F-004 | SP-P-02 | select_candidates | SP-IN-008, SP-IN-010, SP-IN-011 | SP-IN-009 | SP-AO-004 | Deduplicated eligible candidates and exact schedule set | SP-OUT-002 | M24 planning |
| M24 | SP-F-005 | SP-P-02 | select_rooms | SP-IN-008, SP-IN-010, SP-IN-012, SP-IN-013 | SP-IN-009 | SP-AO-005 | Available rooms/layout versions and conflict list | SP-OUT-002 | M24 planning |
| M24 | SP-F-006 | SP-P-02 | configure_rules | SP-IN-014 | — | SP-AO-006 | Validated hard/soft allocation policy snapshot | SP-OUT-002 | M24 planning |
| M24 | SP-F-007 | SP-P-02 | configure_special | SP-IN-011, SP-IN-015 | — | SP-AO-007 | Restricted special seat requirement and feasibility | SP-OUT-002 | M24 planning |
| M24 | SP-F-008 | SP-P-02 | preview_capacity | SP-IN-008, SP-IN-010, SP-IN-011, SP-IN-012, SP-IN-013, SP-IN-014, SP-IN-015 | SP-IN-009 | SP-AO-008 | Effective capacity, candidate count and shortage | SP-OUT-002 | M24 planning |
| M24 | SP-F-009 | SP-P-03 | generate | SP-IN-017 | SP-IN-022 | SP-AO-009 | Generation job status and draft assignment set | SP-OUT-003 | M24 generation |
| M24 | SP-F-010 | SP-P-03 | read_issues | SP-IN-017, SP-IN-023 | SP-IN-022 | SP-AO-010 | Unallocated candidates and blocking constraints | SP-OUT-003 | M24 generation |
| M24 | SP-F-011 | SP-P-03 | lock | SP-IN-017, SP-IN-018, SP-IN-019, SP-IN-021 | SP-IN-020 | SP-AO-011 | Locked assignment IDs and revision | SP-OUT-003 | M24 generation |
| M24 | SP-F-012 | SP-P-03 | move | SP-IN-017, SP-IN-018, SP-IN-019 | SP-IN-020 | SP-AO-012 | Changed seat pair or collision rejection | SP-OUT-003 | M24 generation |
| M24 | SP-F-013 | SP-P-03 | regenerate | SP-IN-017, SP-IN-021 | SP-IN-022 | SP-AO-013 | New draft preserving locked assignments | SP-OUT-003 | M24 generation |
| M24 | SP-F-014 | SP-P-03 | validate | SP-IN-017, SP-IN-023 | — | SP-AO-014 | Validation findings and publish readiness | SP-OUT-003 | M24 generation |
| M24 | SP-F-015 | SP-P-04 | submit | SP-IN-024 | — | SP-AO-015 | Submitted plan revision and fingerprint | SP-OUT-004 | M24 approval |
| M24 | SP-F-016 | SP-P-04 | review | SP-IN-024, SP-IN-025 | — | SP-AO-016 | Review decision and approval reference | SP-OUT-004 | M24 approval |
| M24 | SP-F-017 | SP-P-04 | publish | SP-IN-024, SP-IN-027 | — | SP-AO-017 | Published plan and current revision receipt | SP-OUT-004 | M24 approval |
| M24 | SP-F-018 | SP-P-04 | revise | SP-IN-024, SP-IN-026 | — | SP-AO-018 | New draft revision and affected artifacts | SP-OUT-004 | M24 approval |
| M24 | SP-F-019 | SP-P-05 | read_grid | SP-IN-029, SP-IN-033 | — | SP-AO-019 | Room grid and utilization with denominator | SP-OUT-005 | M24 reporting |
| M24 | SP-F-020 | SP-P-05 | read_seat | SP-IN-030, SP-IN-033 | — | SP-AO-020 | Authorized candidate seat location | SP-OUT-005 | M24 reporting |
| M24 | SP-F-021 | SP-P-05 | render_sheets | SP-IN-029, SP-IN-031 | — | SP-AO-021 | Door/bench artifact status and reference | SP-OUT-005 | M24 reporting |
| M24 | SP-F-022 | SP-P-05 | render_duties | SP-IN-029, SP-IN-031 | — | SP-AO-022 | Invigilator sheet with scoped duty data | SP-OUT-005 | M24 reporting |
| M24 | SP-F-023 | SP-P-05 | export | SP-IN-029, SP-IN-030, SP-IN-031, SP-IN-032, SP-IN-033 | — | SP-AO-023 | Authorized PDF/print result | SP-OUT-005 | M24 reporting |
| M25 | STP-F-001 | STP-P-01 | login | STP-IN-001, STP-IN-002 | — | STP-AO-001 | M05 session with server-bound student identity | STP-OUT-001 | M05 auth / M06 identity |
| M25 | STP-F-002 | STP-P-01 | read_profile | STP-IN-003, STP-IN-004 | — | STP-AO-002 | Own allowed profile projection | STP-OUT-001 | M06 student profile |
| M25 | STP-F-003 | STP-P-01 | read_history | STP-IN-003, STP-IN-004 | — | STP-AO-003 | Own historical enrollments | STP-OUT-001 | M06 enrollment history |
| M25 | STP-F-004 | STP-P-01 | read_subjects | STP-IN-003, STP-IN-004 | — | STP-AO-004 | Own enrolled subject list | STP-OUT-001 | M06 student subjects |
| M25 | STP-F-005 | STP-P-02 | read_routine | STP-IN-006, STP-IN-008 | STP-IN-005 | STP-AO-005 | Published effective class routine | STP-OUT-002 | M14 published routine |
| M25 | STP-F-006 | STP-P-02 | read_syllabus | STP-IN-007, STP-IN-008 | STP-IN-005 | STP-AO-006 | Published applicable syllabus | STP-OUT-002 | M13 published syllabus |
| M25 | STP-F-007 | STP-P-02 | read_notices | STP-IN-008 | STP-IN-005 | STP-AO-007 | Relevant published notices | STP-OUT-002 | M02 notices |
| M25 | STP-F-008 | STP-P-03 | read_exam | STP-IN-009, STP-IN-012 | — | STP-AO-008 | Own published exam schedule and roll | STP-OUT-003 | M20 examination |
| M25 | STP-F-009 | STP-P-03 | download_admit | STP-IN-009, STP-IN-010 | — | STP-AO-009 | Own eligible authorized admit PDF or denial | STP-OUT-003 | M23 admit card |
| M25 | STP-F-010 | STP-P-03 | read_seat | STP-IN-009, STP-IN-011, STP-IN-012 | — | STP-AO-010 | Own published room/seat only | STP-OUT-003 | M24 seat plan |
| M25 | STP-F-011 | STP-P-04 | read_result | STP-IN-013, STP-IN-014, STP-IN-016 | — | STP-AO-011 | Own published result and version | STP-OUT-004 | M21 published result |
| M25 | STP-F-012 | STP-P-04 | download_marksheet | STP-IN-013, STP-IN-015 | — | STP-AO-012 | Own authorized current or explicitly allowed marksheet | STP-OUT-004 | M22 marksheet |
| M25 | STP-F-013 | STP-P-04 | read_history_result | STP-IN-013, STP-IN-014, STP-IN-016 | — | STP-AO-013 | Own permitted historical results | STP-OUT-004 | M21 historical result |
| M25 | STP-F-014 | STP-P-05 | change_password | STP-IN-017, STP-IN-018, STP-IN-019 | — | STP-AO-014 | M05 password-change outcome; no echo | STP-OUT-005 | M05 password |
| M25 | STP-F-015 | STP-P-05 | change_language | STP-IN-020 | — | STP-AO-015 | Saved language preference | STP-OUT-005 | M05 preferences |
| M25 | STP-F-016 | STP-P-05 | logout | STP-IN-021 | — | STP-AO-016 | Session termination outcome | STP-OUT-005 | M05 session |
| M26 | TEP-F-001 | TEP-P-01 | login | TEP-IN-001, TEP-IN-002 | — | TEP-AO-001 | M05 session with active staff and grant scope | TEP-OUT-001 | M05 auth / M07 staff identity |
| M26 | TEP-F-002 | TEP-P-01 | read_profile | TEP-IN-003, TEP-IN-004 | — | TEP-AO-002 | Own allowed staff profile | TEP-OUT-001 | M07 teacher profile |
| M26 | TEP-F-003 | TEP-P-01 | read_assignments | TEP-IN-003, TEP-IN-004 | — | TEP-AO-003 | Effective assigned class-subject pairs | TEP-OUT-001 | M07 assignment |
| M26 | TEP-F-004 | TEP-P-01 | read_students | TEP-IN-003, TEP-IN-004 | — | TEP-AO-004 | Minimal student roster in exact grant scope | TEP-OUT-001 | M06 scoped student list / M07 grant |
| M26 | TEP-F-005 | TEP-P-02 | read_routine | TEP-IN-005, TEP-IN-006, TEP-IN-007 | — | TEP-AO-005 | Own published routine and exceptions | TEP-OUT-002 | M14 routine |
| M26 | TEP-F-006 | TEP-P-02 | read_workload | TEP-IN-005, TEP-IN-006, TEP-IN-007 | — | TEP-AO-006 | Own workload by effective date | TEP-OUT-002 | M07/M14 workload |
| M26 | TEP-F-007 | TEP-P-02 | read_notices | TEP-IN-005, TEP-IN-007 | — | TEP-AO-007 | Relevant published notices | TEP-OUT-002 | M02 notices |
| M26 | TEP-F-008 | TEP-P-03 | create_question | TEP-IN-008, TEP-IN-009 | — | TEP-AO-008 | M17 question draft and validation receipt | TEP-OUT-003 | M17 question authoring |
| M26 | TEP-F-009 | TEP-P-03 | read_review | TEP-IN-008, TEP-IN-013 | — | TEP-AO-009 | Own question revision and review status | TEP-OUT-003 | M17 review status |
| M26 | TEP-F-010 | TEP-P-03 | build_paper | TEP-IN-008, TEP-IN-010 | — | TEP-AO-010 | M18 authorized paper draft receipt | TEP-OUT-003 | M18 paper builder |
| M26 | TEP-F-011 | TEP-P-03 | generate_paper | TEP-IN-008, TEP-IN-011 | — | TEP-AO-011 | M19 generation job/proposal status | TEP-OUT-003 | M19 generator |
| M26 | TEP-F-012 | TEP-P-03 | read_paper | TEP-IN-008, TEP-IN-012 | — | TEP-AO-012 | Authorized paper projection; key excluded unless separately granted | TEP-OUT-003 | M18 artifact service |
| M26 | TEP-F-013 | TEP-P-04 | read_duty | TEP-IN-014, TEP-IN-016, TEP-IN-018 | — | TEP-AO-013 | Own exam duty list | TEP-OUT-004 | M20 exam duties |
| M26 | TEP-F-014 | TEP-P-04 | enter_marks | TEP-IN-014, TEP-IN-015 | — | TEP-AO-014 | M20 marks command receipt or scoped validation errors | TEP-OUT-004 | M20 marks |
| M26 | TEP-F-015 | TEP-P-04 | read_marks | TEP-IN-014, TEP-IN-018 | — | TEP-AO-015 | Assigned subject marks completion projection | TEP-OUT-004 | M20 marks progress |
| M26 | TEP-F-016 | TEP-P-04 | read_results | TEP-IN-014, TEP-IN-017, TEP-IN-018 | — | TEP-AO-016 | Permitted published/authorized result projection | TEP-OUT-004 | M21 scoped results |
| M26 | TEP-F-017 | TEP-P-05 | read_leave | TEP-IN-023 | — | TEP-AO-017 | Own leave balance with approved policy period | TEP-OUT-005 | M09 leave balance |
| M26 | TEP-F-018 | TEP-P-05 | request_leave | TEP-IN-019 | — | TEP-AO-018 | M09 leave request and actual status | TEP-OUT-005 | M09 leave request |
| M26 | TEP-F-019 | TEP-P-05 | read_leave_status | TEP-IN-023 | — | TEP-AO-019 | Own leave history and decision status | TEP-OUT-005 | M09 leave status |
| M26 | TEP-F-020 | TEP-P-05 | change_preferences | TEP-IN-020, TEP-IN-021 | — | TEP-AO-020 | M05 independent password/language outcomes | TEP-OUT-005 | M05 password/preferences |
| M26 | TEP-F-021 | TEP-P-05 | logout | TEP-IN-022 | — | TEP-AO-021 | M05 session revoked | TEP-OUT-005 | M05 session |
| M27 | PR-F-001 | PR-P-01 | create | PR-IN-001, PR-IN-002, PR-IN-008 | — | PR-AO-001 | Draft batch ID and effective date | PR-OUT-001 | M27 planning |
| M27 | PR-F-002 | PR-P-01 | map_class | PR-IN-003, PR-IN-004 | — | PR-AO-002 | Source/target class mapping or invalid mapping | PR-OUT-001 | M27 planning |
| M27 | PR-F-003 | PR-P-01 | configure_roll | PR-IN-006, PR-IN-007 | — | PR-AO-003 | Approved deterministic roll rule candidate | PR-OUT-001 | M27 planning |
| M27 | PR-F-004 | PR-P-01 | select_result | PR-IN-005 | — | PR-AO-004 | Published applicable result batch reference | PR-OUT-001 | M27 planning |
| M27 | PR-F-005 | PR-P-02 | recommend | PR-IN-010, PR-IN-012, PR-IN-015 | PR-IN-011 | PR-AO-005 | Recommendations and exception reasons | PR-OUT-002 | M27 candidate service |
| M27 | PR-F-006 | PR-P-02 | select_candidates | PR-IN-010, PR-IN-014 | — | PR-AO-006 | Selected source enrollments and count | PR-OUT-002 | M27 candidate service |
| M27 | PR-F-007 | PR-P-02 | override | PR-IN-010, PR-IN-012, PR-IN-013 | — | PR-AO-007 | Override request and reason | PR-OUT-002 | M27 candidate service |
| M27 | PR-F-008 | PR-P-02 | set_outcome | PR-IN-010, PR-IN-012, PR-IN-013 | — | PR-AO-008 | Repeat/graduate outcome and placement requirement | PR-OUT-002 | M27 candidate service |
| M27 | PR-F-009 | PR-P-02 | read_issues | PR-IN-014, PR-IN-015 | — | PR-AO-009 | Exceptions and blockers by candidate | PR-OUT-002 | M27 candidate service |
| M27 | PR-F-010 | PR-P-03 | select_placement | PR-IN-016, PR-IN-020 | PR-IN-019 | PR-AO-010 | Target section validity and reservation-aware vacancy | PR-OUT-003 | M27/M06/M12 |
| M27 | PR-F-011 | PR-P-03 | select_subjects | PR-IN-016, PR-IN-018 | — | PR-AO-011 | Approved required/optional subject combination | PR-OUT-003 | M27/M06/M12 |
| M27 | PR-F-012 | PR-P-03 | preview_roll | PR-IN-016, PR-IN-017 | PR-IN-019 | PR-AO-012 | Deterministic proposed rolls and duplicates | PR-OUT-003 | M27/M06/M12 |
| M27 | PR-F-013 | PR-P-03 | validate | PR-IN-016, PR-IN-017, PR-IN-018, PR-IN-020 | PR-IN-019 | PR-AO-013 | Selected plan validation and fingerprint | PR-OUT-003 | M27/M06/M12 |
| M27 | PR-F-014 | PR-P-04 | submit | None; server context | PR-IN-021 | PR-AO-014 | Submitted plan revision and hash | PR-OUT-004 | M27 approval with M06 |
| M27 | PR-F-015 | PR-P-04 | review | PR-IN-022 | PR-IN-021 | PR-AO-015 | Approval decision for exact frozen plan | PR-OUT-004 | M27 approval with M06 |
| M27 | PR-F-016 | PR-P-04 | execute | PR-IN-023 | PR-IN-021 | PR-AO-016 | Atomic committed enrollment links or failure receipt | PR-OUT-004 | M27 approval with M06 |
| M27 | PR-F-017 | PR-P-04 | retry | PR-IN-023 | PR-IN-021 | PR-AO-017 | Prior receipt or retry result with no duplicates | PR-OUT-004 | M27 approval with M06 |
| M27 | PR-F-018 | PR-P-04 | read_failure | PR-IN-025 | PR-IN-021 | PR-AO-018 | Rollback/failure details and retry eligibility | PR-OUT-004 | M27 approval with M06 |
| M27 | PR-F-019 | PR-P-05 | read_history | PR-IN-026, PR-IN-030 | — | PR-AO-019 | Immutable historical source/target enrollment link | PR-OUT-005 | M27 history with M06 |
| M27 | PR-F-020 | PR-P-05 | request_correction | PR-IN-026, PR-IN-027 | — | PR-AO-020 | Authorized correction request and impact | PR-OUT-005 | M27 history with M06 |
| M27 | PR-F-021 | PR-P-05 | apply_correction | PR-IN-026, PR-IN-027 | — | PR-AO-021 | New correction record and safe M06 outcome | PR-OUT-005 | M27 history with M06 |
| M27 | PR-F-022 | PR-P-05 | read_reports | PR-IN-028, PR-IN-030 | — | PR-AO-022 | Promotion/repeat/graduation and exception rows | PR-OUT-005 | M27 history with M06 |
| M27 | PR-F-023 | PR-P-05 | export | PR-IN-028, PR-IN-029, PR-IN-030 | — | PR-AO-023 | Scoped export artifact and filters | PR-OUT-005 | M27 history with M06 |
