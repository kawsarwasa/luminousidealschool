> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M24-03 — Page Structure and Filter Applicability | Automatic Seat Plan

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

## Page sections

### SP-P-01 — Room layout

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| SP-P-01-S01 | Context and filters | room; layout status; version | Scope derived from permission/identity; user selection cannot broaden scope. |
| SP-P-01-S02 | Source records / current revision | M24 layout with M12 | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| SP-P-01-S03 | Action workspace | SP-F-001, SP-F-002, SP-F-003 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| SP-P-01-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| SP-F-001 | Pin M12 classroom, validate rows/benches/seat count |
| SP-F-002 | Unique seat identity and no allocation to disabled seat |
| SP-F-003 | Version approved before plan use |

### SP-P-02 — Seat plan setup

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| SP-P-02-S01 | Context and filters | year; exam; exact session; class; room | Scope derived from permission/identity; user selection cannot broaden scope. |
| SP-P-02-S02 | Source records / current revision | M24 planning | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| SP-P-02-S03 | Action workspace | SP-F-004, SP-F-005, SP-F-006, SP-F-007, SP-F-008 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| SP-P-02-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| SP-F-004 | Exact M20 exam session and candidate identities |
| SP-F-005 | Actual capacity and room-time conflict checks |
| SP-F-006 | Hard/soft distinctions explicit, no invented policy |
| SP-F-007 | Authorized candidate request and eligible seat |
| SP-F-008 | Compare eligible unique seats and candidates |

### SP-P-03 — Generation and adjustment

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| SP-P-03-S01 | Context and filters | year; exam; session; plan; job status | Scope derived from permission/identity; user selection cannot broaden scope. |
| SP-P-03-S02 | Source records / current revision | M24 generation | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| SP-P-03-S03 | Action workspace | SP-F-009, SP-F-010, SP-F-011, SP-F-012, SP-F-013, SP-F-014 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| SP-P-03-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| SP-F-009 | Immutable input snapshot, distinct shortage and unresolved status |
| SP-F-010 | Explicit reason, no invented seat |
| SP-F-011 | Stable candidate/seat identity preserved |
| SP-F-012 | Revalidate one candidate and one seat per session |
| SP-F-013 | Preserve locks, reject stale inputs |
| SP-F-014 | No duplicates, disabled seats or room-time overlaps |

### SP-P-04 — Approval and publication

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| SP-P-04-S01 | Context and filters | year; exam; session; plan status | Scope derived from permission/identity; user selection cannot broaden scope. |
| SP-P-04-S02 | Source records / current revision | M24 approval | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| SP-P-04-S03 | Action workspace | SP-F-015, SP-F-016, SP-F-017, SP-F-018 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| SP-P-04-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| SP-F-015 | Complete valid plan and source fingerprint |
| SP-F-016 | M05 policy and scope |
| SP-F-017 | Approved current version only |
| SP-F-018 | New version, old snapshot unchanged |

### SP-P-05 — Reports

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| SP-P-05-S01 | Context and filters | year; exam; session; room; class | Scope derived from permission/identity; user selection cannot broaden scope. |
| SP-P-05-S02 | Source records / current revision | M24 reporting | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| SP-P-05-S03 | Action workspace | SP-F-019, SP-F-020, SP-F-021, SP-F-022, SP-F-023 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| SP-P-05-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| SP-F-019 | Actual allocated/available counts |
| SP-F-020 | Published own record or authorized officer |
| SP-F-021 | Pinned version |
| SP-F-022 | Authorized M20 duties |
| SP-F-023 | Approved/private output per permissions |

## Common behavior

Filters use authorized academic combinations and explicit scope; cascading changes clear invalid dependent selections. No automatic widening to all schools or all students. Read-only automatic values are not editable. Exact fields, page/dialog placements, report columns and state-transition rules require Steps 04–10.

## Page field and output cross-reference
| Page | Input IDs | Output ID |
| --- | --- | --- |
| SP-P-01 | SP-IN-001, SP-IN-002, SP-IN-003, SP-IN-004, SP-IN-005, SP-IN-006, SP-IN-007 | SP-OUT-001 |
| SP-P-02 | SP-IN-008, SP-IN-009, SP-IN-010, SP-IN-011, SP-IN-012, SP-IN-013, SP-IN-014, SP-IN-015, SP-IN-016 | SP-OUT-002 |
| SP-P-03 | SP-IN-017, SP-IN-018, SP-IN-019, SP-IN-020, SP-IN-021, SP-IN-022, SP-IN-023 | SP-OUT-003 |
| SP-P-04 | SP-IN-024, SP-IN-025, SP-IN-026, SP-IN-027, SP-IN-028 | SP-OUT-004 |
| SP-P-05 | SP-IN-029, SP-IN-030, SP-IN-031, SP-IN-032, SP-IN-033 | SP-OUT-005 |

