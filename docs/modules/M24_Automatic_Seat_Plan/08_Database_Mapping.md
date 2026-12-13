> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M24-08 — Automatic Seat Plan: Database Mapping

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Master schema excerpt
Exact table definitions below extracted from byte-verified GitHub Master blob 7e258134f40444c84be525148a34049c6a888d1a; no SQL/migration generated. All tables inherit master UUID PK, timestamps, school_id tenant FK, and audit actor columns as applicable, unless global exception. Composite school+id target constraints or equivalent tenant enforcement. RESTRICT referenced history; FK indexes proposed by actual query plans.

#### `room_layout_versions`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `classroom_id` | UUID | NOT NULL | classrooms.id |
| `version` | INTEGER | NOT NULL | — |
| `rows` | SMALLINT | NOT NULL | — |
| `columns` | SMALLINT | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |

**Constraints:** U(classroom,version); positive layout; approved immutable

#### `room_seats`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `layout_version_id` | UUID | NOT NULL | room_layout_versions.id |
| `row_no` | SMALLINT | NOT NULL | — |
| `bench_no` | SMALLINT | NOT NULL | — |
| `seat_position` | SMALLINT | NOT NULL | — |
| `seat_label` | VARCHAR(40) | NOT NULL | — |
| `is_available` | BOOLEAN | NOT NULL; default true | — |

**Constraints:** U(layout,row,bench,position); U(layout,seat_label)

#### `seat_plans`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `exam_id` | UUID | NOT NULL | exams.id |
| `session_reference` | VARCHAR(60) | NOT NULL | — |
| `version` | INTEGER | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default draft | — |
| `approved_by` | UUID | NULL | users.id |

**Constraints:** U(exam,session_reference,version); one effective approved plan/session

#### `seat_plan_schedules`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `seat_plan_id` | UUID | NOT NULL | seat_plans.id |
| `exam_schedule_id` | UUID | NOT NULL | exam_schedules.id |

**Constraints:** U(plan,schedule); same exam; session overlap validated

#### `seat_plan_rooms`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `seat_plan_id` | UUID | NOT NULL | seat_plans.id |
| `classroom_id` | UUID | NOT NULL | classrooms.id |
| `layout_version_id` | UUID | NOT NULL | room_layout_versions.id |

**Constraints:** U(plan,classroom); layout belongs to room

#### `seat_assignments`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `seat_plan_id` | UUID | NOT NULL | seat_plans.id |
| `seat_plan_room_id` | UUID | NOT NULL | seat_plan_rooms.id |
| `candidate_id` | UUID | NOT NULL | exam_candidates.id |
| `room_seat_id` | UUID | NOT NULL | room_seats.id |
| `is_locked` | BOOLEAN | NOT NULL; default false | — |

**Constraints:** U(plan,candidate); U(plan_room,room_seat); room/layout/session consistency

#### `seat_plan_generation_jobs`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `seat_plan_id` | UUID | NOT NULL | seat_plans.id |
| `rule_snapshot` | JSONB | NOT NULL | — |
| `status` | VARCHAR(20) | NOT NULL; default queued | — |
| `error_summary` | JSONB | NULL | — |

**Constraints:** validated rules; job idempotent

#### `seat_plan_artifacts`

| Column | Type | Required / default | FK target |
|---|---|---|---|
| `seat_plan_id` | UUID | NOT NULL | seat_plans.id |
| `artifact_type` | VARCHAR(30) | NOT NULL | — |
| `file_id` | UUID | NOT NULL | media_files.id |

**Constraints:** private or explicitly published minimal projection

## Reused sources
M12 classrooms; M20 exams/exam_schedules/exam_candidates/candidate_subjects; M05 approval/media_files

## Field storage mapping
| Field ID | Label | Storage/source | Validation |
| --- | --- | --- | --- |
| SP-IN-001 | room | room_layout_versions.classroom_id | M12 capacity and active room |
| SP-IN-002 | rows | room_layout_versions.rows | positive bounded |
| SP-IN-003 | benches per row | room_layout_versions.columns | positive; explicit layout interpretation |
| SP-IN-004 | seat position | room_seats.seat_position | positive unique row/bench/position |
| SP-IN-005 | seat label | room_seats.seat_label | unique within layout |
| SP-IN-006 | available | room_seats.is_available | false excludes seat; approved version immutable |
| SP-IN-007 | Context filters: room / layout status / version | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| SP-IN-008 | exam | seat_plans.exam_id | authorized exam |
| SP-IN-009 | session reference | seat_plans.session_reference | pinned exact M20 schedule set, G01/G06 |
| SP-IN-010 | schedules | seat_plan_schedules.exam_schedule_id | same exam, coherent overlapping session |
| SP-IN-011 | candidates | exam_candidates (read) | eligible union deduplicated by candidate, explicit exclusion reason |
| SP-IN-012 | rooms | seat_plan_rooms.classroom_id | available and no competing time interval |
| SP-IN-013 | layout version | seat_plan_rooms.layout_version_id | approved belongs to room |
| SP-IN-014 | mixing/order rule | seat_plan_generation_jobs.rule_snapshot | explicit hard/soft classification |
| SP-IN-015 | special seat requests | rule_snapshot (proposal) | minimal accommodation data; restrict access |
| SP-IN-016 | Context filters: year / exam / exact session / class / room | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| SP-IN-017 | plan | seat_assignments.seat_plan_id | editable draft exact revision |
| SP-IN-018 | candidate | seat_assignments.candidate_id | eligible session |
| SP-IN-019 | seat | seat_assignments.room_seat_id | available and pinned room layout |
| SP-IN-020 | room link | seat_assignments.seat_plan_room_id | same plan and room |
| SP-IN-021 | lock | seat_assignments.is_locked | preserve exact mapping on regeneration |
| SP-IN-022 | job | seat_plan_generation_jobs.id | idempotent and pinned snapshot |
| SP-IN-023 | Context filters: year / exam / session / plan / job status | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| SP-IN-024 | plan revision | seat_plans.id | same exam/session |
| SP-IN-025 | review decision | M05 approval service; seat_plans.approved_by | valid scoped reviewer |
| SP-IN-026 | revision reason | M05 audit; G06 | required when changing published plan |
| SP-IN-027 | publish confirmation | seat_plans.status | all candidates valid and capacity rechecked |
| SP-IN-028 | Context filters: year / exam / session / plan status | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |
| SP-IN-029 | room/class | seat_plan_rooms / exam_candidates (read) | authorized scope |
| SP-IN-030 | candidate | seat_assignments.candidate_id | own or scoped staff |
| SP-IN-031 | artifact type | seat_plan_artifacts.artifact_type | door/bench/invigilator/grid projection |
| SP-IN-032 | format | render request | PDF/print private or explicitly minimal public |
| SP-IN-033 | Context filters: year / exam / session / room / class | request only | dependent options resolved from server; reset incompatible filters; no unbounded query |

## Carry-forward gaps
| Gap | Finding | Target milestone |
| --- | --- | --- |
| G01 | Exam schedule/eligibility lineage | Master exam_schedules lacks explicit revision/effective lineage and exam candidate eligibility decision history; propose version/lineage in 00.06, not silent columns. M20 current schedule and session contract must resolve before M23/M24 issue. | 00.06, Phase11 |
| G02 | Exam automatic scheduling | Master no dedicated exam solver job/room booking table. Need approved scheduling job, resource allocation authority and conflict/transaction design; no invented routine table reuse. | 00.06, Phase11 |
| G06 | Seat plan resource/session | Define session identity, exact schedule revision mapping, competing room booking lock, layout size bounds, job snapshots and publication history; no unsupported physical columns. | 00.06/00.07, Phase11 |
| G08 | Cross-module security and rendering | Exact accepted permission IDs, event names and envelopes, server endpoints, private files, session revocation, scoped imports, visual regression and performance need independent verification. No new permission role hardcoding. | 00.07, Phase01/02/16 |

## Transaction boundary
Read only until owner command. Scope and expected revision validated again under canonical locks; stable IDs, no competing lock order; approval and execution separate; idempotent retry returns receipt. Reconcile exact DB constraints, revision columns, indexes, rollback and migrations in 00.06; do not introduce undocumented columns in implementation.

## R2 logical constraints and index candidates

Unique layout coordinates/labels, plan/candidate, plan-room/seat; same layout/room and exam/session consistency via service and proposed FK. Physical room/candidate booking concurrency and session identity lineage require 00.06; index plan exam/session/status, room plan/classroom, candidate and seat lookup.

No physical migration or new columns approved here. Map all added logical controls to canonical owner service; unresolved lineage/receipt schema remains in 00.06. Cross-row/parent rules require transaction and scoped service validation, exact DDL/EXPLAIN and concurrent tests later.
