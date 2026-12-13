> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M24-07 — Automatic Seat Plan: Module Integration

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Source ownership
M12 classrooms; M20 exams/exam_schedules/exam_candidates/candidate_subjects; M05 approval/media_files.

| Contract ID | Provider | Consumer | Operation | Request | Response | Failure |
| --- | --- | --- | --- | --- | --- | --- |
| SP-INT-01 | M20,M12 | M24 | Session and layout resources | exam, schedule IDs/revisions, rooms | eligible union, real intervals, capacity and available rooms | Invalid session or overlapping room blocks |
| SP-INT-02 | M24 | M25,M26 | Published seat projection | candidate/session, actor and purpose | own seat or permitted room list | Unpublished or unrelated candidate denied |

## Shared request and response
Proposed logical envelope: school/actor from authenticated context, operation, resource IDs, expected revision/hash, correlation and idempotency key for commands. Response: status, permitted payload, source revision, receipt, validation issues. Canonical names/envelope must reconcile accepted M04/M05/M06 event register in 00.07; these are not approved event names. Read-only operations never emit write events. Proposed domain change notification in transaction outbox, deduplicated by event identity and version; no delivery assumed.

## Permission/action register
| Function | Action (proposed label) | Owner | Scope |
| --- | --- | --- | --- |
| SP-F-001 | create_layout | M24 layout with M12 | Pin M12 classroom, validate rows/benches/seat count |
| SP-F-002 | set_unavailable | M24 layout with M12 | Unique seat identity and no allocation to disabled seat |
| SP-F-003 | review_layout | M24 layout with M12 | Version approved before plan use |
| SP-F-004 | select_candidates | M24 planning | Exact M20 exam session and candidate identities |
| SP-F-005 | select_rooms | M24 planning | Actual capacity and room-time conflict checks |
| SP-F-006 | configure_rules | M24 planning | Hard/soft distinctions explicit, no invented policy |
| SP-F-007 | configure_special | M24 planning | Authorized candidate request and eligible seat |
| SP-F-008 | preview_capacity | M24 planning | Compare eligible unique seats and candidates |
| SP-F-009 | generate | M24 generation | Immutable input snapshot, distinct shortage and unresolved status |
| SP-F-010 | read_issues | M24 generation | Explicit reason, no invented seat |
| SP-F-011 | lock | M24 generation | Stable candidate/seat identity preserved |
| SP-F-012 | move | M24 generation | Revalidate one candidate and one seat per session |
| SP-F-013 | regenerate | M24 generation | Preserve locks, reject stale inputs |
| SP-F-014 | validate | M24 generation | No duplicates, disabled seats or room-time overlaps |
| SP-F-015 | submit | M24 approval | Complete valid plan and source fingerprint |
| SP-F-016 | review | M24 approval | M05 policy and scope |
| SP-F-017 | publish | M24 approval | Approved current version only |
| SP-F-018 | revise | M24 approval | New version, old snapshot unchanged |
| SP-F-019 | read_grid | M24 reporting | Actual allocated/available counts |
| SP-F-020 | read_seat | M24 reporting | Published own record or authorized officer |
| SP-F-021 | render_sheets | M24 reporting | Pinned version |
| SP-F-022 | render_duties | M24 reporting | Authorized M20 duties |
| SP-F-023 | export | M24 reporting | Approved/private output per permissions |

## R2 owner-service contract refinement

Session key is exact exam + approved schedule revision set, not free-text label. Proposed same session requires same date and compatible common time window; differing intervals require explicit grouping policy and actual overlap checks, not label equality. Candidate union deduplicated by candidate ID; detect same student across overlapping sessions. Available seats=min(M12 room capacity, available unique layout seats); zero and unknown distinguished. Lock fixed candidate/seat pairs; reject incompatible locks, blocked seats, overlap or capacity shortage. Solver timeout/unknown differs from proven infeasible. Proposal cannot publish until independent completeness and permission checks; approval binds full plan fingerprint. Schedule/layout changes invalidate pending plan and flag published impact for controlled revision.

Shared M05/M06 event envelope is authoritative (event_id maps event_outbox.id; institution_id maps school_id; configuration_version M04 only). Reuse existing event_outbox/event_deliveries; append audit and outbox atomically with committed business mutation, dispatch after commit, deduplicate consumer effect; stale/out-of-order event re-reads current authorized source. No raw marks, names, private URLs or secrets in event payload; use authorized change reference. No new event name claimed registered. Proposed action labels below are not permission registry IDs.

| Function | Action label | Owner | Result |
| --- | --- | --- | --- |
| SP-F-001 | create_layout | M24 layout with M12 | SP-AO-001 |
| SP-F-002 | set_unavailable | M24 layout with M12 | SP-AO-002 |
| SP-F-003 | review_layout | M24 layout with M12 | SP-AO-003 |
| SP-F-004 | select_candidates | M24 planning | SP-AO-004 |
| SP-F-005 | select_rooms | M24 planning | SP-AO-005 |
| SP-F-006 | configure_rules | M24 planning | SP-AO-006 |
| SP-F-007 | configure_special | M24 planning | SP-AO-007 |
| SP-F-008 | preview_capacity | M24 planning | SP-AO-008 |
| SP-F-009 | generate | M24 generation | SP-AO-009 |
| SP-F-010 | read_issues | M24 generation | SP-AO-010 |
| SP-F-011 | lock | M24 generation | SP-AO-011 |
| SP-F-012 | move | M24 generation | SP-AO-012 |
| SP-F-013 | regenerate | M24 generation | SP-AO-013 |
| SP-F-014 | validate | M24 generation | SP-AO-014 |
| SP-F-015 | submit | M24 approval | SP-AO-015 |
| SP-F-016 | review | M24 approval | SP-AO-016 |
| SP-F-017 | publish | M24 approval | SP-AO-017 |
| SP-F-018 | revise | M24 approval | SP-AO-018 |
| SP-F-019 | read_grid | M24 reporting | SP-AO-019 |
| SP-F-020 | read_seat | M24 reporting | SP-AO-020 |
| SP-F-021 | render_sheets | M24 reporting | SP-AO-021 |
| SP-F-022 | render_duties | M24 reporting | SP-AO-022 |
| SP-F-023 | export | M24 reporting | SP-AO-023 |
