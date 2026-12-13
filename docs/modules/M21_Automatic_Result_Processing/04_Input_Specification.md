> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M21-04 — Automatic Result Processing: Input Specification

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

R required; C conditional on selected action; O optional; A auto/read-only; combinations such as A/C require owner validation. UUID values are references, not free text. No defaults assumed except Master explicit defaults. Page-level candidate function mapping is deliberately broader than final per-control applicability.

| ID | Page | Field | Type | Applicability | Source/storage | Validation | Page function candidates |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RP-IN-001 | RP-P-01 | exam | UUID FK | R | result_processing_batches.exam_id | same school/year | RP-F-001, RP-F-002, RP-F-003, RP-F-004 |
| RP-IN-002 | RP-P-01 | exam class | UUID FK | R | result_processing_batches.exam_class_id | belongs to exam | RP-F-001, RP-F-002, RP-F-003, RP-F-004 |
| RP-IN-003 | RP-P-01 | marks fingerprint | hex 64 | A | result_processing_batches.marks_snapshot_hash | verify M20 approval | RP-F-001, RP-F-002, RP-F-003, RP-F-004 |
| RP-IN-004 | RP-P-01 | rule snapshot | JSONB | A | result_processing_batches.rule_snapshot | approved M04/M20 versions, full precision and required policies | RP-F-001, RP-F-002, RP-F-003, RP-F-004 |
| RP-IN-005 | RP-P-01 | candidate scope | multi UUID | A | exam_candidates (read) | eligible candidates only | RP-F-001, RP-F-002, RP-F-003, RP-F-004 |
| RP-IN-006 | RP-P-01 | Context filters: year / exam / class / marks approval revision | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | RP-F-001, RP-F-002, RP-F-003, RP-F-004 |
| RP-IN-007 | RP-P-02 | batch | UUID FK | R | results.batch_id | same exam class, frozen inputs | RP-F-005, RP-F-006, RP-F-007, RP-F-008, RP-F-009, RP-F-010, RP-F-011 |
| RP-IN-008 | RP-P-02 | component marks | Decimal or null | A | result_component_snapshots.obtained_marks | read approved values, never edit | RP-F-005, RP-F-006, RP-F-007, RP-F-008, RP-F-009, RP-F-010, RP-F-011 |
| RP-IN-009 | RP-P-02 | component status | enum | A | result_component_snapshots.assessment_status | preserve explicit source state | RP-F-005, RP-F-006, RP-F-007, RP-F-008, RP-F-009, RP-F-010, RP-F-011 |
| RP-IN-010 | RP-P-02 | optional/weight profile | JSONB | A | result_processing_batches.rule_snapshot | configured complete, invalid blocks | RP-F-005, RP-F-006, RP-F-007, RP-F-008, RP-F-009, RP-F-010, RP-F-011 |
| RP-IN-011 | RP-P-02 | calculate confirmation | command | C | M21 batch service | idempotent; no direct result editing | RP-F-005, RP-F-006, RP-F-007, RP-F-008, RP-F-009, RP-F-010, RP-F-011 |
| RP-IN-012 | RP-P-02 | Context filters: year / exam / class / batch | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | RP-F-005, RP-F-006, RP-F-007, RP-F-008, RP-F-009, RP-F-010, RP-F-011 |
| RP-IN-013 | RP-P-03 | result batch | UUID FK | R | result_processing_batches.id | authorized version | RP-F-012, RP-F-013, RP-F-014, RP-F-015, RP-F-016 |
| RP-IN-014 | RP-P-03 | subject | UUID FK | C | candidate_subjects.exam_subject_id (read) | within exam class | RP-F-012, RP-F-013, RP-F-014, RP-F-015, RP-F-016 |
| RP-IN-015 | RP-P-03 | candidate | UUID FK | C | results.candidate_id | same scope | RP-F-012, RP-F-013, RP-F-014, RP-F-015, RP-F-016 |
| RP-IN-016 | RP-P-03 | format | enum | O | render request only | PDF/XLSX no other scope | RP-F-012, RP-F-013, RP-F-014, RP-F-015, RP-F-016 |
| RP-IN-017 | RP-P-03 | merit policy | JSONB | A | rule_snapshot | explicit enable/tie rule, otherwise no rank | RP-F-012, RP-F-013, RP-F-014, RP-F-015, RP-F-016 |
| RP-IN-018 | RP-P-03 | Context filters: year / exam / class / subject / batch | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | RP-F-012, RP-F-013, RP-F-014, RP-F-015, RP-F-016 |
| RP-IN-019 | RP-P-04 | batch | UUID FK | R | result_approvals.batch_id | exact immutable revision | RP-F-017, RP-F-018, RP-F-019, RP-F-020 |
| RP-IN-020 | RP-P-04 | review decision | enum | R | result_approvals.decision | M05 approval scope | RP-F-017, RP-F-018, RP-F-019, RP-F-020 |
| RP-IN-021 | RP-P-04 | comments | text | C | result_approvals.comments | required on reject | RP-F-017, RP-F-018, RP-F-019, RP-F-020 |
| RP-IN-022 | RP-P-04 | publish command | command | C | result_publications | approved and unchanged snapshot; server timestamp | RP-F-017, RP-F-018, RP-F-019, RP-F-020 |
| RP-IN-023 | RP-P-04 | Context filters: year / exam / class / status | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | RP-F-017, RP-F-018, RP-F-019, RP-F-020 |
| RP-IN-024 | RP-P-05 | prior result | UUID FK | R | result_revisions.previous_result_id | approved version for same candidate | RP-F-021, RP-F-022, RP-F-023, RP-F-024, RP-F-025 |
| RP-IN-025 | RP-P-05 | new result | UUID FK | A | result_revisions.revised_result_id | greater version; approved new batch | RP-F-021, RP-F-022, RP-F-023, RP-F-024, RP-F-025 |
| RP-IN-026 | RP-P-05 | reason | text | R | result_revisions.reason | authorized rationale | RP-F-021, RP-F-022, RP-F-023, RP-F-024, RP-F-025 |
| RP-IN-027 | RP-P-05 | source revision | hex 64 | A | result_processing_batches.marks_snapshot_hash | must use current approved corrected source | RP-F-021, RP-F-022, RP-F-023, RP-F-024, RP-F-025 |
| RP-IN-028 | RP-P-05 | Context filters: year / exam / class / candidate / revision | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | RP-F-021, RP-F-022, RP-F-023, RP-F-024, RP-F-025 |

## Dialog placement
| Dialog | Page | Function | Purpose | Candidate controls | Behavior |
| --- | --- | --- | --- | --- | --- |
| RP-DLG-001 | RP-P-02 | RP-F-007 | Apply optional subject policy | RP-IN-007, RP-IN-008, RP-IN-009, RP-IN-010, RP-IN-011, RP-IN-012 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-002 | RP-P-02 | RP-F-008 | Apply weighted assessment | RP-IN-007, RP-IN-008, RP-IN-009, RP-IN-010, RP-IN-011, RP-IN-012 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-003 | RP-P-03 | RP-F-016 | Export tabulation | RP-IN-013, RP-IN-014, RP-IN-015, RP-IN-016, RP-IN-017, RP-IN-018 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-004 | RP-P-04 | RP-F-017 | Submit result batch | RP-IN-019, RP-IN-020, RP-IN-021, RP-IN-022, RP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-005 | RP-P-04 | RP-F-018 | Approve or reject | RP-IN-019, RP-IN-020, RP-IN-021, RP-IN-022, RP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-006 | RP-P-04 | RP-F-019 | Publish approved result | RP-IN-019, RP-IN-020, RP-IN-021, RP-IN-022, RP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-007 | RP-P-05 | RP-F-022 | Request result correction | RP-IN-024, RP-IN-025, RP-IN-026, RP-IN-027, RP-IN-028 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-008 | RP-P-05 | RP-F-023 | Reprocess new revision | RP-IN-024, RP-IN-025, RP-IN-026, RP-IN-027, RP-IN-028 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-009 | RP-P-05 | RP-F-024 | Supersede after approval | RP-IN-024, RP-IN-025, RP-IN-026, RP-IN-027, RP-IN-028 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

## R2 action-specific refinement — proposed

Existing R1 page candidates remain historical; this matrix narrows them by action. Selected record identity, school, actor, grant, applicable source revision and operation key are server context, not new user-entered fields. Auto/C fields are resolved or validated by owner; selection does not imply authorization. Exact physical request field names and permission IDs are not asserted approved. Controls may be inherited from a prior wizard step; issue/approval actions bind the prior validated selection fingerprint.

| Function | Page | Action | Input/control IDs | Server-derived IDs | Action output ID | Output / receipt | Existing output group | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RP-F-001 | RP-P-01 | select_snapshot | RP-IN-001, RP-IN-002 | RP-IN-003 | RP-AO-001 | Approved marks hash and matching candidate scope | RP-OUT-001 | M21 result processing |
| RP-F-002 | RP-P-01 | select_rules | RP-IN-001, RP-IN-002 | RP-IN-004 | RP-AO-002 | Pinned grading/rule profile and validation issues | RP-OUT-001 | M21 result processing |
| RP-F-003 | RP-P-01 | validate | RP-IN-001, RP-IN-002 | RP-IN-003, RP-IN-004, RP-IN-005 | RP-AO-003 | Ready/not ready with required missing components | RP-OUT-001 | M21 result processing |
| RP-F-004 | RP-P-01 | preview | RP-IN-001, RP-IN-002 | RP-IN-003, RP-IN-004, RP-IN-005 | RP-AO-004 | Preview fingerprint and eligible/excluded counts | RP-OUT-001 | M21 result processing |
| RP-F-005 | RP-P-02 | calculate_subject | RP-IN-007, RP-IN-011 | RP-IN-008, RP-IN-009, RP-IN-010 | RP-AO-005 | Subject obtained/full marks and unrounded percentage | RP-OUT-002 | M21 calculation |
| RP-F-006 | RP-P-02 | calculate_pass | RP-IN-007, RP-IN-011 | RP-IN-008, RP-IN-009, RP-IN-010 | RP-AO-006 | Component pass outcomes and failure reasons | RP-OUT-002 | M21 calculation |
| RP-F-007 | RP-P-02 | apply_optional | RP-IN-007, RP-IN-011 | RP-IN-008, RP-IN-009, RP-IN-010 | RP-AO-007 | Optional subject treatment per rule snapshot | RP-OUT-002 | M21 calculation |
| RP-F-008 | RP-P-02 | apply_weights | RP-IN-007, RP-IN-011 | RP-IN-008, RP-IN-009, RP-IN-010 | RP-AO-008 | Weighted contribution by configured assessment | RP-OUT-002 | M21 calculation |
| RP-F-009 | RP-P-02 | calculate_overall | RP-IN-007, RP-IN-011 | RP-IN-008, RP-IN-009, RP-IN-010 | RP-AO-009 | Overall GPA/status and rule version | RP-OUT-002 | M21 calculation |
| RP-F-010 | RP-P-02 | classify_status | RP-IN-007 | RP-IN-008, RP-IN-009, RP-IN-010 | RP-AO-010 | Missing/absent/withheld classification and blockers | RP-OUT-002 | M21 calculation |
| RP-F-011 | RP-P-02 | read_issues | RP-IN-007, RP-IN-012 | — | RP-AO-011 | Calculation issues with source references | RP-OUT-002 | M21 calculation |
| RP-F-012 | RP-P-03 | read_individual | RP-IN-013, RP-IN-015 | — | RP-AO-012 | Individual subject results and total/GPA/status | RP-OUT-003 | M21 reporting |
| RP-F-013 | RP-P-03 | read_tabulation | RP-IN-013, RP-IN-014, RP-IN-018 | — | RP-AO-013 | Class tabulation with candidate rows | RP-OUT-003 | M21 reporting |
| RP-F-014 | RP-P-03 | read_distribution | RP-IN-013, RP-IN-014, RP-IN-018 | — | RP-AO-014 | Grade/GPA distribution with denominator/exclusions | RP-OUT-003 | M21 reporting |
| RP-F-015 | RP-P-03 | calculate_merit | RP-IN-013 | RP-IN-017 | RP-AO-015 | Rank or disabled reason; tie policy version | RP-OUT-003 | M21 reporting |
| RP-F-016 | RP-P-03 | export | RP-IN-013, RP-IN-014, RP-IN-016, RP-IN-018 | — | RP-AO-016 | Private tabulation artifact and filters | RP-OUT-003 | M21 reporting |
| RP-F-017 | RP-P-04 | submit | RP-IN-019 | — | RP-AO-017 | Submitted result batch and frozen source hash | RP-OUT-004 | M21 approval and publication |
| RP-F-018 | RP-P-04 | review | RP-IN-019, RP-IN-020, RP-IN-021 | — | RP-AO-018 | Approval decision and batch revision | RP-OUT-004 | M21 approval and publication |
| RP-F-019 | RP-P-04 | publish | RP-IN-019, RP-IN-022 | — | RP-AO-019 | Published version IDs and effective publication receipt | RP-OUT-004 | M21 approval and publication |
| RP-F-020 | RP-P-04 | read_status | RP-IN-023 | — | RP-AO-020 | Publication and revision state | RP-OUT-004 | M21 approval and publication |
| RP-F-021 | RP-P-05 | inspect_impact | RP-IN-024, RP-IN-028 | RP-IN-027 | RP-AO-021 | Affected result and document/promotion dependencies | RP-OUT-005 | M21 revision service |
| RP-F-022 | RP-P-05 | request_revision | RP-IN-024, RP-IN-026 | RP-IN-027 | RP-AO-022 | Revision request and reason | RP-OUT-005 | M21 revision service |
| RP-F-023 | RP-P-05 | reprocess | RP-IN-024, RP-IN-026 | RP-IN-027 | RP-AO-023 | New draft result version and fresh calculation issues | RP-OUT-005 | M21 revision service |
| RP-F-024 | RP-P-05 | supersede | RP-IN-024, RP-IN-026 | RP-IN-025, RP-IN-027 | RP-AO-024 | Approved supersession and atomic current pointer | RP-OUT-005 | M21 revision service |
| RP-F-025 | RP-P-05 | read_result | RP-IN-024, RP-IN-028 | — | RP-AO-025 | Authorized exact version; not found/denied otherwise | RP-OUT-005 | M21 revision service |
