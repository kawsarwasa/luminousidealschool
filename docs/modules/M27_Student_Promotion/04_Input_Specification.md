> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M27-04 — Student Promotion: Input Specification

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

R required; C conditional on selected action; O optional; A auto/read-only; combinations such as A/C require owner validation. UUID values are references, not free text. No defaults assumed except Master explicit defaults. Page-level candidate function mapping is deliberately broader than final per-control applicability.

| ID | Page | Field | Type | Applicability | Source/storage | Validation | Page function candidates |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PR-IN-001 | PR-P-01 | source year | UUID FK | R | promotion_batches.source_year_id | authorized M04 year | PR-F-001, PR-F-002, PR-F-003, PR-F-004 |
| PR-IN-002 | PR-P-01 | target year | UUID FK | R | promotion_batches.target_year_id | later than source | PR-F-001, PR-F-002, PR-F-003, PR-F-004 |
| PR-IN-003 | PR-P-01 | source class | UUID FK | R | promotion_class_mappings.source_class_id | valid source M12 | PR-F-001, PR-F-002, PR-F-003, PR-F-004 |
| PR-IN-004 | PR-P-01 | target class | UUID FK | C | promotion_class_mappings.target_class_id | null only graduation | PR-F-001, PR-F-002, PR-F-003, PR-F-004 |
| PR-IN-005 | PR-P-01 | result batch | UUID FK | C | promotion_batches.result_batch_id | published applicable result, manual policy exception explicit | PR-F-001, PR-F-002, PR-F-003, PR-F-004 |
| PR-IN-006 | PR-P-01 | roll rule type | text 40 | R | promotion_roll_rules.rule_type | approved deterministic order | PR-F-001, PR-F-002, PR-F-003, PR-F-004 |
| PR-IN-007 | PR-P-01 | roll configuration | JSONB | R | promotion_roll_rules.configuration | tie rule and scope explicit | PR-F-001, PR-F-002, PR-F-003, PR-F-004 |
| PR-IN-008 | PR-P-01 | effective date | date | R | promotion_batches.effective_date | target year policy | PR-F-001, PR-F-002, PR-F-003, PR-F-004 |
| PR-IN-009 | PR-P-01 | Context filters: source year / target year / source class / batch status | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | PR-F-001, PR-F-002, PR-F-003, PR-F-004 |
| PR-IN-010 | PR-P-02 | source enrollment | UUID FK | R | promotion_records.old_enrollment_id | effective source M06 record | PR-F-005, PR-F-006, PR-F-007, PR-F-008, PR-F-009 |
| PR-IN-011 | PR-P-02 | student | UUID FK | A | promotion_records.student_id | derive same source enrollment | PR-F-005, PR-F-006, PR-F-007, PR-F-008, PR-F-009 |
| PR-IN-012 | PR-P-02 | decision | enum | R | promotion_records.decision | promote/repeat/graduate/exception; explicit policy | PR-F-005, PR-F-006, PR-F-007, PR-F-008, PR-F-009 |
| PR-IN-013 | PR-P-02 | reason | text | C | promotion_records.reason | required on override/exception | PR-F-005, PR-F-006, PR-F-007, PR-F-008, PR-F-009 |
| PR-IN-014 | PR-P-02 | selected candidates | multi UUID | R | promotion_records | explicit scope, dedupe by student | PR-F-005, PR-F-006, PR-F-007, PR-F-008, PR-F-009 |
| PR-IN-015 | PR-P-02 | Context filters: source year / source class / decision type | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | PR-F-005, PR-F-006, PR-F-007, PR-F-008, PR-F-009 |
| PR-IN-016 | PR-P-03 | target class section | UUID FK | C | promotion_records.target_class_section_id | M12 year/class/section/medium/group/shift | PR-F-010, PR-F-011, PR-F-012, PR-F-013 |
| PR-IN-017 | PR-P-03 | target roll | integer | A/C | promotion_records.target_roll | positive, no duplicate M06 scope | PR-F-010, PR-F-011, PR-F-012, PR-F-013 |
| PR-IN-018 | PR-P-03 | subjects | multi UUID | C | M06 student_subjects service | M12 applicability and optional policy | PR-F-010, PR-F-011, PR-F-012, PR-F-013 |
| PR-IN-019 | PR-P-03 | capacity | integer | A | M12/M06/M10 shared read | physical and reservation-aware capacity, recheck at execution | PR-F-010, PR-F-011, PR-F-012, PR-F-013 |
| PR-IN-020 | PR-P-03 | Context filters: target year / class / section / shift / group | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | PR-F-010, PR-F-011, PR-F-012, PR-F-013 |
| PR-IN-021 | PR-P-04 | batch revision | opaque token | A | proposed immutable plan receipt G07 | exact preview fingerprint | PR-F-014, PR-F-015, PR-F-016, PR-F-017, PR-F-018 |
| PR-IN-022 | PR-P-04 | review decision | enum | R | M05 approval; promotion_batches.approved_by | scoped reviewer | PR-F-014, PR-F-015, PR-F-016, PR-F-017, PR-F-018 |
| PR-IN-023 | PR-P-04 | execute confirmation | command | C | M27/M06 transaction | approved unchanged batch; idempotency key | PR-F-014, PR-F-015, PR-F-016, PR-F-017, PR-F-018 |
| PR-IN-024 | PR-P-04 | new enrollment | UUID FK | A | promotion_records.new_enrollment_id | M06 returns identity; null for graduation | PR-F-014, PR-F-015, PR-F-016, PR-F-017, PR-F-018 |
| PR-IN-025 | PR-P-04 | Context filters: source/target year / batch / status | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | PR-F-014, PR-F-015, PR-F-016, PR-F-017, PR-F-018 |
| PR-IN-026 | PR-P-05 | promotion record | UUID FK | R | promotion_records.id | same authorized school/year | PR-F-019, PR-F-020, PR-F-021, PR-F-022, PR-F-023 |
| PR-IN-027 | PR-P-05 | correction reason | text | C | M05 audit and M06 correction | reason and version required | PR-F-019, PR-F-020, PR-F-021, PR-F-022, PR-F-023 |
| PR-IN-028 | PR-P-05 | report type | enum | O | read projection | promoted/repeat/graduated/exceptions/roll | PR-F-019, PR-F-020, PR-F-021, PR-F-022, PR-F-023 |
| PR-IN-029 | PR-P-05 | format | enum | O | render request | PDF/XLSX scope rechecked | PR-F-019, PR-F-020, PR-F-021, PR-F-022, PR-F-023 |
| PR-IN-030 | PR-P-05 | Context filters: source/target year / class / student / status | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | PR-F-019, PR-F-020, PR-F-021, PR-F-022, PR-F-023 |

## Dialog placement
| Dialog | Page | Function | Purpose | Candidate controls | Behavior |
| --- | --- | --- | --- | --- | --- |
| PR-DLG-001 | PR-P-01 | PR-F-001 | Create promotion batch | PR-IN-001, PR-IN-002, PR-IN-003, PR-IN-004, PR-IN-005, PR-IN-006, PR-IN-007, PR-IN-008, PR-IN-009 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-002 | PR-P-01 | PR-F-002 | Configure class mapping | PR-IN-001, PR-IN-002, PR-IN-003, PR-IN-004, PR-IN-005, PR-IN-006, PR-IN-007, PR-IN-008, PR-IN-009 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-003 | PR-P-01 | PR-F-003 | Configure roll rule | PR-IN-001, PR-IN-002, PR-IN-003, PR-IN-004, PR-IN-005, PR-IN-006, PR-IN-007, PR-IN-008, PR-IN-009 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-004 | PR-P-02 | PR-F-005 | Generate recommendation | PR-IN-010, PR-IN-011, PR-IN-012, PR-IN-013, PR-IN-014, PR-IN-015 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-005 | PR-P-02 | PR-F-007 | Set manual override | PR-IN-010, PR-IN-011, PR-IN-012, PR-IN-013, PR-IN-014, PR-IN-015 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-006 | PR-P-02 | PR-F-008 | Assign repeat or graduation | PR-IN-010, PR-IN-011, PR-IN-012, PR-IN-013, PR-IN-014, PR-IN-015 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-007 | PR-P-04 | PR-F-014 | Submit promotion plan | PR-IN-021, PR-IN-022, PR-IN-023, PR-IN-024, PR-IN-025 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-008 | PR-P-04 | PR-F-015 | Approve or reject | PR-IN-021, PR-IN-022, PR-IN-023, PR-IN-024, PR-IN-025 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-009 | PR-P-04 | PR-F-016 | Execute approved promotion | PR-IN-021, PR-IN-022, PR-IN-023, PR-IN-024, PR-IN-025 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-010 | PR-P-04 | PR-F-017 | Retry batch | PR-IN-021, PR-IN-022, PR-IN-023, PR-IN-024, PR-IN-025 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-011 | PR-P-05 | PR-F-020 | Request correction | PR-IN-026, PR-IN-027, PR-IN-028, PR-IN-029, PR-IN-030 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-012 | PR-P-05 | PR-F-021 | Apply authorized correction | PR-IN-026, PR-IN-027, PR-IN-028, PR-IN-029, PR-IN-030 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-013 | PR-P-05 | PR-F-023 | Export report | PR-IN-026, PR-IN-027, PR-IN-028, PR-IN-029, PR-IN-030 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

## R2 action-specific refinement — proposed

Existing R1 page candidates remain historical; this matrix narrows them by action. Selected record identity, school, actor, grant, applicable source revision and operation key are server context, not new user-entered fields. Auto/C fields are resolved or validated by owner; selection does not imply authorization. Exact physical request field names and permission IDs are not asserted approved. Controls may be inherited from a prior wizard step; issue/approval actions bind the prior validated selection fingerprint.

| Function | Page | Action | Input/control IDs | Server-derived IDs | Action output ID | Output / receipt | Existing output group | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PR-F-001 | PR-P-01 | create | PR-IN-001, PR-IN-002, PR-IN-008 | — | PR-AO-001 | Draft batch ID and effective date | PR-OUT-001 | M27 planning |
| PR-F-002 | PR-P-01 | map_class | PR-IN-003, PR-IN-004 | — | PR-AO-002 | Source/target class mapping or invalid mapping | PR-OUT-001 | M27 planning |
| PR-F-003 | PR-P-01 | configure_roll | PR-IN-006, PR-IN-007 | — | PR-AO-003 | Approved deterministic roll rule candidate | PR-OUT-001 | M27 planning |
| PR-F-004 | PR-P-01 | select_result | PR-IN-005 | — | PR-AO-004 | Published applicable result batch reference | PR-OUT-001 | M27 planning |
| PR-F-005 | PR-P-02 | recommend | PR-IN-010, PR-IN-012, PR-IN-015 | PR-IN-011 | PR-AO-005 | Recommendations and exception reasons | PR-OUT-002 | M27 candidate service |
| PR-F-006 | PR-P-02 | select_candidates | PR-IN-010, PR-IN-014 | — | PR-AO-006 | Selected source enrollments and count | PR-OUT-002 | M27 candidate service |
| PR-F-007 | PR-P-02 | override | PR-IN-010, PR-IN-012, PR-IN-013 | — | PR-AO-007 | Override request and reason | PR-OUT-002 | M27 candidate service |
| PR-F-008 | PR-P-02 | set_outcome | PR-IN-010, PR-IN-012, PR-IN-013 | — | PR-AO-008 | Repeat/graduate outcome and placement requirement | PR-OUT-002 | M27 candidate service |
| PR-F-009 | PR-P-02 | read_issues | PR-IN-014, PR-IN-015 | — | PR-AO-009 | Exceptions and blockers by candidate | PR-OUT-002 | M27 candidate service |
| PR-F-010 | PR-P-03 | select_placement | PR-IN-016, PR-IN-020 | PR-IN-019 | PR-AO-010 | Target section validity and reservation-aware vacancy | PR-OUT-003 | M27/M06/M12 |
| PR-F-011 | PR-P-03 | select_subjects | PR-IN-016, PR-IN-018 | — | PR-AO-011 | Approved required/optional subject combination | PR-OUT-003 | M27/M06/M12 |
| PR-F-012 | PR-P-03 | preview_roll | PR-IN-016, PR-IN-017 | PR-IN-019 | PR-AO-012 | Deterministic proposed rolls and duplicates | PR-OUT-003 | M27/M06/M12 |
| PR-F-013 | PR-P-03 | validate | PR-IN-016, PR-IN-017, PR-IN-018, PR-IN-020 | PR-IN-019 | PR-AO-013 | Selected plan validation and fingerprint | PR-OUT-003 | M27/M06/M12 |
| PR-F-014 | PR-P-04 | submit | None; server context | PR-IN-021 | PR-AO-014 | Submitted plan revision and hash | PR-OUT-004 | M27 approval with M06 |
| PR-F-015 | PR-P-04 | review | PR-IN-022 | PR-IN-021 | PR-AO-015 | Approval decision for exact frozen plan | PR-OUT-004 | M27 approval with M06 |
| PR-F-016 | PR-P-04 | execute | PR-IN-023 | PR-IN-021 | PR-AO-016 | Atomic committed enrollment links or failure receipt | PR-OUT-004 | M27 approval with M06 |
| PR-F-017 | PR-P-04 | retry | PR-IN-023 | PR-IN-021 | PR-AO-017 | Prior receipt or retry result with no duplicates | PR-OUT-004 | M27 approval with M06 |
| PR-F-018 | PR-P-04 | read_failure | PR-IN-025 | PR-IN-021 | PR-AO-018 | Rollback/failure details and retry eligibility | PR-OUT-004 | M27 approval with M06 |
| PR-F-019 | PR-P-05 | read_history | PR-IN-026, PR-IN-030 | — | PR-AO-019 | Immutable historical source/target enrollment link | PR-OUT-005 | M27 history with M06 |
| PR-F-020 | PR-P-05 | request_correction | PR-IN-026, PR-IN-027 | — | PR-AO-020 | Authorized correction request and impact | PR-OUT-005 | M27 history with M06 |
| PR-F-021 | PR-P-05 | apply_correction | PR-IN-026, PR-IN-027 | — | PR-AO-021 | New correction record and safe M06 outcome | PR-OUT-005 | M27 history with M06 |
| PR-F-022 | PR-P-05 | read_reports | PR-IN-028, PR-IN-030 | — | PR-AO-022 | Promotion/repeat/graduation and exception rows | PR-OUT-005 | M27 history with M06 |
| PR-F-023 | PR-P-05 | export | PR-IN-028, PR-IN-029, PR-IN-030 | — | PR-AO-023 | Scoped export artifact and filters | PR-OUT-005 | M27 history with M06 |
