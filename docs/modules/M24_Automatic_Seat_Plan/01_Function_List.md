> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M24-01 — Function List | Automatic Seat Plan

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

## Scope and dependencies

Dependencies: M12,M20,M05. Master table inventory: `room_layout_versions,room_seats,seat_plans,seat_plan_schedules,seat_plan_rooms,seat_assignments,seat_plan_generation_jobs,seat_plan_artifacts`. Exact table ownership and per-column mapping are subject to Step 08. Shared sources never duplicated.

## Function register

| Function ID | Function | Page ID | Proposed action | Owner/service | Validation or expected outcome |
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

## Boundaries

Every action requires M05 server-side authorization, school scope and applicable object scope. Proposed action labels are not fixed role names or accepted permission IDs. Read actions cannot mutate domain records; writes require authoritative service, concurrency validation and audit. Error, empty, unauthorized and dependency-unavailable states are explicit. Missing institutional policy blocks dependent operations rather than inventing default values. No online exams, RFID, attendance, fees, guardian portal, AI question generation or new module.
