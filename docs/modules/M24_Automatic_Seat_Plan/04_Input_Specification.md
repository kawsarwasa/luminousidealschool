> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M24-04 — Automatic Seat Plan: Input Specification

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

R required; C conditional on selected action; O optional; A auto/read-only; combinations such as A/C require owner validation. UUID values are references, not free text. No defaults assumed except Master explicit defaults. Page-level candidate function mapping is deliberately broader than final per-control applicability.

| ID | Page | Field | Type | Applicability | Source/storage | Validation | Page function candidates |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SP-IN-001 | SP-P-01 | room | UUID FK | R | room_layout_versions.classroom_id | M12 capacity and active room | SP-F-001, SP-F-002, SP-F-003 |
| SP-IN-002 | SP-P-01 | rows | smallint | R | room_layout_versions.rows | positive bounded | SP-F-001, SP-F-002, SP-F-003 |
| SP-IN-003 | SP-P-01 | benches per row | smallint | R | room_layout_versions.columns | positive; explicit layout interpretation | SP-F-001, SP-F-002, SP-F-003 |
| SP-IN-004 | SP-P-01 | seat position | smallint repeating | R | room_seats.seat_position | positive unique row/bench/position | SP-F-001, SP-F-002, SP-F-003 |
| SP-IN-005 | SP-P-01 | seat label | text 40 | A/C | room_seats.seat_label | unique within layout | SP-F-001, SP-F-002, SP-F-003 |
| SP-IN-006 | SP-P-01 | available | boolean | R | room_seats.is_available | false excludes seat; approved version immutable | SP-F-001, SP-F-002, SP-F-003 |
| SP-IN-007 | SP-P-01 | Context filters: room / layout status / version | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | SP-F-001, SP-F-002, SP-F-003 |
| SP-IN-008 | SP-P-02 | exam | UUID FK | R | seat_plans.exam_id | authorized exam | SP-F-004, SP-F-005, SP-F-006, SP-F-007, SP-F-008 |
| SP-IN-009 | SP-P-02 | session reference | text 60 | A | seat_plans.session_reference | pinned exact M20 schedule set, G01/G06 | SP-F-004, SP-F-005, SP-F-006, SP-F-007, SP-F-008 |
| SP-IN-010 | SP-P-02 | schedules | multi UUID | R | seat_plan_schedules.exam_schedule_id | same exam, coherent overlapping session | SP-F-004, SP-F-005, SP-F-006, SP-F-007, SP-F-008 |
| SP-IN-011 | SP-P-02 | candidates | multi UUID | A/R | exam_candidates (read) | eligible union deduplicated by candidate, explicit exclusion reason | SP-F-004, SP-F-005, SP-F-006, SP-F-007, SP-F-008 |
| SP-IN-012 | SP-P-02 | rooms | multi UUID | R | seat_plan_rooms.classroom_id | available and no competing time interval | SP-F-004, SP-F-005, SP-F-006, SP-F-007, SP-F-008 |
| SP-IN-013 | SP-P-02 | layout version | UUID FK per room | R | seat_plan_rooms.layout_version_id | approved belongs to room | SP-F-004, SP-F-005, SP-F-006, SP-F-007, SP-F-008 |
| SP-IN-014 | SP-P-02 | mixing/order rule | typed JSON | R | seat_plan_generation_jobs.rule_snapshot | explicit hard/soft classification | SP-F-004, SP-F-005, SP-F-006, SP-F-007, SP-F-008 |
| SP-IN-015 | SP-P-02 | special seat requests | typed rows | O | rule_snapshot (proposal) | minimal accommodation data; restrict access | SP-F-004, SP-F-005, SP-F-006, SP-F-007, SP-F-008 |
| SP-IN-016 | SP-P-02 | Context filters: year / exam / exact session / class / room | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | SP-F-004, SP-F-005, SP-F-006, SP-F-007, SP-F-008 |
| SP-IN-017 | SP-P-03 | plan | UUID FK | R | seat_assignments.seat_plan_id | editable draft exact revision | SP-F-009, SP-F-010, SP-F-011, SP-F-012, SP-F-013, SP-F-014 |
| SP-IN-018 | SP-P-03 | candidate | UUID FK | C | seat_assignments.candidate_id | eligible session | SP-F-009, SP-F-010, SP-F-011, SP-F-012, SP-F-013, SP-F-014 |
| SP-IN-019 | SP-P-03 | seat | UUID FK | C | seat_assignments.room_seat_id | available and pinned room layout | SP-F-009, SP-F-010, SP-F-011, SP-F-012, SP-F-013, SP-F-014 |
| SP-IN-020 | SP-P-03 | room link | UUID FK | A | seat_assignments.seat_plan_room_id | same plan and room | SP-F-009, SP-F-010, SP-F-011, SP-F-012, SP-F-013, SP-F-014 |
| SP-IN-021 | SP-P-03 | lock | boolean | O | seat_assignments.is_locked | preserve exact mapping on regeneration | SP-F-009, SP-F-010, SP-F-011, SP-F-012, SP-F-013, SP-F-014 |
| SP-IN-022 | SP-P-03 | job | UUID FK | A | seat_plan_generation_jobs.id | idempotent and pinned snapshot | SP-F-009, SP-F-010, SP-F-011, SP-F-012, SP-F-013, SP-F-014 |
| SP-IN-023 | SP-P-03 | Context filters: year / exam / session / plan / job status | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | SP-F-009, SP-F-010, SP-F-011, SP-F-012, SP-F-013, SP-F-014 |
| SP-IN-024 | SP-P-04 | plan revision | UUID FK | R | seat_plans.id | same exam/session | SP-F-015, SP-F-016, SP-F-017, SP-F-018 |
| SP-IN-025 | SP-P-04 | review decision | enum | R | M05 approval service; seat_plans.approved_by | valid scoped reviewer | SP-F-015, SP-F-016, SP-F-017, SP-F-018 |
| SP-IN-026 | SP-P-04 | revision reason | text | C | M05 audit; G06 | required when changing published plan | SP-F-015, SP-F-016, SP-F-017, SP-F-018 |
| SP-IN-027 | SP-P-04 | publish confirmation | command | C | seat_plans.status | all candidates valid and capacity rechecked | SP-F-015, SP-F-016, SP-F-017, SP-F-018 |
| SP-IN-028 | SP-P-04 | Context filters: year / exam / session / plan status | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | SP-F-015, SP-F-016, SP-F-017, SP-F-018 |
| SP-IN-029 | SP-P-05 | room/class | FK context | O | seat_plan_rooms / exam_candidates (read) | authorized scope | SP-F-019, SP-F-020, SP-F-021, SP-F-022, SP-F-023 |
| SP-IN-030 | SP-P-05 | candidate | UUID FK | C | seat_assignments.candidate_id | own or scoped staff | SP-F-019, SP-F-020, SP-F-021, SP-F-022, SP-F-023 |
| SP-IN-031 | SP-P-05 | artifact type | enum | R | seat_plan_artifacts.artifact_type | door/bench/invigilator/grid projection | SP-F-019, SP-F-020, SP-F-021, SP-F-022, SP-F-023 |
| SP-IN-032 | SP-P-05 | format | enum | C | render request | PDF/print private or explicitly minimal public | SP-F-019, SP-F-020, SP-F-021, SP-F-022, SP-F-023 |
| SP-IN-033 | SP-P-05 | Context filters: year / exam / session / room / class | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | SP-F-019, SP-F-020, SP-F-021, SP-F-022, SP-F-023 |

## Dialog placement
| Dialog | Page | Function | Purpose | Candidate controls | Behavior |
| --- | --- | --- | --- | --- | --- |
| SP-DLG-001 | SP-P-01 | SP-F-001 | Create room layout version | SP-IN-001, SP-IN-002, SP-IN-003, SP-IN-004, SP-IN-005, SP-IN-006, SP-IN-007 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-002 | SP-P-01 | SP-F-002 | Mark unavailable seats | SP-IN-001, SP-IN-002, SP-IN-003, SP-IN-004, SP-IN-005, SP-IN-006, SP-IN-007 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-003 | SP-P-01 | SP-F-003 | Review layout | SP-IN-001, SP-IN-002, SP-IN-003, SP-IN-004, SP-IN-005, SP-IN-006, SP-IN-007 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-004 | SP-P-02 | SP-F-006 | Configure mixing and allocation order | SP-IN-008, SP-IN-009, SP-IN-010, SP-IN-011, SP-IN-012, SP-IN-013, SP-IN-014, SP-IN-015, SP-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-005 | SP-P-02 | SP-F-007 | Record special seats | SP-IN-008, SP-IN-009, SP-IN-010, SP-IN-011, SP-IN-012, SP-IN-013, SP-IN-014, SP-IN-015, SP-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-006 | SP-P-03 | SP-F-009 | Generate seat proposal | SP-IN-017, SP-IN-018, SP-IN-019, SP-IN-020, SP-IN-021, SP-IN-022, SP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-007 | SP-P-03 | SP-F-011 | Lock existing seats | SP-IN-017, SP-IN-018, SP-IN-019, SP-IN-020, SP-IN-021, SP-IN-022, SP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-008 | SP-P-03 | SP-F-012 | Rearrange seats | SP-IN-017, SP-IN-018, SP-IN-019, SP-IN-020, SP-IN-021, SP-IN-022, SP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-009 | SP-P-03 | SP-F-013 | Regenerate | SP-IN-017, SP-IN-018, SP-IN-019, SP-IN-020, SP-IN-021, SP-IN-022, SP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-010 | SP-P-04 | SP-F-015 | Submit plan | SP-IN-024, SP-IN-025, SP-IN-026, SP-IN-027, SP-IN-028 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-011 | SP-P-04 | SP-F-016 | Approve or reject plan | SP-IN-024, SP-IN-025, SP-IN-026, SP-IN-027, SP-IN-028 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-012 | SP-P-04 | SP-F-017 | Publish plan | SP-IN-024, SP-IN-025, SP-IN-026, SP-IN-027, SP-IN-028 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-013 | SP-P-04 | SP-F-018 | Revise published plan | SP-IN-024, SP-IN-025, SP-IN-026, SP-IN-027, SP-IN-028 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-014 | SP-P-05 | SP-F-021 | Produce door and bench sheets | SP-IN-029, SP-IN-030, SP-IN-031, SP-IN-032, SP-IN-033 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-015 | SP-P-05 | SP-F-022 | Produce invigilator list | SP-IN-029, SP-IN-030, SP-IN-031, SP-IN-032, SP-IN-033 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-016 | SP-P-05 | SP-F-023 | Export and print | SP-IN-029, SP-IN-030, SP-IN-031, SP-IN-032, SP-IN-033 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

## R2 action-specific refinement — proposed

Existing R1 page candidates remain historical; this matrix narrows them by action. Selected record identity, school, actor, grant, applicable source revision and operation key are server context, not new user-entered fields. Auto/C fields are resolved or validated by owner; selection does not imply authorization. Exact physical request field names and permission IDs are not asserted approved. Controls may be inherited from a prior wizard step; issue/approval actions bind the prior validated selection fingerprint.

| Function | Page | Action | Input/control IDs | Server-derived IDs | Action output ID | Output / receipt | Existing output group | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SP-F-001 | SP-P-01 | create_layout | SP-IN-001, SP-IN-002, SP-IN-003, SP-IN-004, SP-IN-005 | — | SP-AO-001 | Draft room layout and unique seat coordinates | SP-OUT-001 | M24 layout with M12 |
| SP-F-002 | SP-P-01 | set_unavailable | SP-IN-001, SP-IN-005, SP-IN-006 | — | SP-AO-002 | Availability revision; affected assignments warning | SP-OUT-001 | M24 layout with M12 |
| SP-F-003 | SP-P-01 | review_layout | SP-IN-001, SP-IN-007 | — | SP-AO-003 | Approved/rejected layout revision and issue list | SP-OUT-001 | M24 layout with M12 |
| SP-F-004 | SP-P-02 | select_candidates | SP-IN-008, SP-IN-010, SP-IN-011 | SP-IN-009 | SP-AO-004 | Deduplicated eligible candidates and exact schedule set | SP-OUT-002 | M24 planning |
| SP-F-005 | SP-P-02 | select_rooms | SP-IN-008, SP-IN-010, SP-IN-012, SP-IN-013 | SP-IN-009 | SP-AO-005 | Available rooms/layout versions and conflict list | SP-OUT-002 | M24 planning |
| SP-F-006 | SP-P-02 | configure_rules | SP-IN-014 | — | SP-AO-006 | Validated hard/soft allocation policy snapshot | SP-OUT-002 | M24 planning |
| SP-F-007 | SP-P-02 | configure_special | SP-IN-011, SP-IN-015 | — | SP-AO-007 | Restricted special seat requirement and feasibility | SP-OUT-002 | M24 planning |
| SP-F-008 | SP-P-02 | preview_capacity | SP-IN-008, SP-IN-010, SP-IN-011, SP-IN-012, SP-IN-013, SP-IN-014, SP-IN-015 | SP-IN-009 | SP-AO-008 | Effective capacity, candidate count and shortage | SP-OUT-002 | M24 planning |
| SP-F-009 | SP-P-03 | generate | SP-IN-017 | SP-IN-022 | SP-AO-009 | Generation job status and draft assignment set | SP-OUT-003 | M24 generation |
| SP-F-010 | SP-P-03 | read_issues | SP-IN-017, SP-IN-023 | SP-IN-022 | SP-AO-010 | Unallocated candidates and blocking constraints | SP-OUT-003 | M24 generation |
| SP-F-011 | SP-P-03 | lock | SP-IN-017, SP-IN-018, SP-IN-019, SP-IN-021 | SP-IN-020 | SP-AO-011 | Locked assignment IDs and revision | SP-OUT-003 | M24 generation |
| SP-F-012 | SP-P-03 | move | SP-IN-017, SP-IN-018, SP-IN-019 | SP-IN-020 | SP-AO-012 | Changed seat pair or collision rejection | SP-OUT-003 | M24 generation |
| SP-F-013 | SP-P-03 | regenerate | SP-IN-017, SP-IN-021 | SP-IN-022 | SP-AO-013 | New draft preserving locked assignments | SP-OUT-003 | M24 generation |
| SP-F-014 | SP-P-03 | validate | SP-IN-017, SP-IN-023 | — | SP-AO-014 | Validation findings and publish readiness | SP-OUT-003 | M24 generation |
| SP-F-015 | SP-P-04 | submit | SP-IN-024 | — | SP-AO-015 | Submitted plan revision and fingerprint | SP-OUT-004 | M24 approval |
| SP-F-016 | SP-P-04 | review | SP-IN-024, SP-IN-025 | — | SP-AO-016 | Review decision and approval reference | SP-OUT-004 | M24 approval |
| SP-F-017 | SP-P-04 | publish | SP-IN-024, SP-IN-027 | — | SP-AO-017 | Published plan and current revision receipt | SP-OUT-004 | M24 approval |
| SP-F-018 | SP-P-04 | revise | SP-IN-024, SP-IN-026 | — | SP-AO-018 | New draft revision and affected artifacts | SP-OUT-004 | M24 approval |
| SP-F-019 | SP-P-05 | read_grid | SP-IN-029, SP-IN-033 | — | SP-AO-019 | Room grid and utilization with denominator | SP-OUT-005 | M24 reporting |
| SP-F-020 | SP-P-05 | read_seat | SP-IN-030, SP-IN-033 | — | SP-AO-020 | Authorized candidate seat location | SP-OUT-005 | M24 reporting |
| SP-F-021 | SP-P-05 | render_sheets | SP-IN-029, SP-IN-031 | — | SP-AO-021 | Door/bench artifact status and reference | SP-OUT-005 | M24 reporting |
| SP-F-022 | SP-P-05 | render_duties | SP-IN-029, SP-IN-031 | — | SP-AO-022 | Invigilator sheet with scoped duty data | SP-OUT-005 | M24 reporting |
| SP-F-023 | SP-P-05 | export | SP-IN-029, SP-IN-030, SP-IN-031, SP-IN-032, SP-IN-033 | — | SP-AO-023 | Authorized PDF/print result | SP-OUT-005 | M24 reporting |
