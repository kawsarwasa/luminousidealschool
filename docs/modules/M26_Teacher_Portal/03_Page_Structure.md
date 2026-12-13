> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M26-03 — Page Structure and Filter Applicability | Teacher Portal

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

## Page sections

### TEP-P-01 — Teacher dashboard and profile

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| TEP-P-01-S01 | Context and filters | own staff identity; authorized year | Scope derived from permission/identity; user selection cannot broaden scope. |
| TEP-P-01-S02 | Source records / current revision | M05/M07 portal facade | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| TEP-P-01-S03 | Action workspace | TEP-F-001, TEP-F-002, TEP-F-003, TEP-F-004 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| TEP-P-01-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| TEP-F-001 | Active staff and scoped grants required |
| TEP-F-002 | Private fields limited to authorized own access |
| TEP-F-003 | Effective date and scope |
| TEP-F-004 | Only assigned class/subject access |

### TEP-P-02 — Routine and workload

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| TEP-P-02-S01 | Context and filters | year; date; assigned class/subject | Scope derived from permission/identity; user selection cannot broaden scope. |
| TEP-P-02-S02 | Source records / current revision | M14/M07 shared read | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| TEP-P-02-S03 | Action workspace | TEP-F-005, TEP-F-006, TEP-F-007 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| TEP-P-02-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| TEP-F-005 | Published version and authorized overlays |
| TEP-F-006 | Actual assigned teaching slots |
| TEP-F-007 | Published relevant audience |

### TEP-P-03 — Question and paper workspace

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| TEP-P-03-S01 | Context and filters | year; assigned class; subject; exam; status | Scope derived from permission/identity; user selection cannot broaden scope. |
| TEP-P-03-S02 | Source records / current revision | M17/M18/M19 services | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| TEP-P-03-S03 | Action workspace | TEP-F-008, TEP-F-009, TEP-F-010, TEP-F-011, TEP-F-012 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| TEP-P-03-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| TEP-F-008 | Reuse M17 validation and assignment scope |
| TEP-F-009 | No unauthorized key or bank export |
| TEP-F-010 | Reuse M18 and exact M20 context |
| TEP-F-011 | Reuse M19 policy and no AI |
| TEP-F-012 | Action-specific question/key access, private export only |

### TEP-P-04 — Examination workspace

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| TEP-P-04-S01 | Context and filters | year; exam; class; subject; duty date | Scope derived from permission/identity; user selection cannot broaden scope. |
| TEP-P-04-S02 | Source records / current revision | M20/M21 services | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| TEP-P-04-S03 | Action workspace | TEP-F-013, TEP-F-014, TEP-F-015, TEP-F-016 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| TEP-P-04-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| TEP-F-013 | Own assigned duty |
| TEP-F-014 | Reuse M20 assigned teacher and component validation |
| TEP-F-015 | Authorized class/subject only |
| TEP-F-016 | M21 publication and permission scope |

### TEP-P-05 — Leave and account

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| TEP-P-05-S01 | Context and filters | own identity; leave year; status | Scope derived from permission/identity; user selection cannot broaden scope. |
| TEP-P-05-S02 | Source records / current revision | M09/M05 services | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| TEP-P-05-S03 | Action workspace | TEP-F-017, TEP-F-018, TEP-F-019, TEP-F-020, TEP-F-021 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| TEP-P-05-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| TEP-F-017 | Own M09 authoritative balance |
| TEP-F-018 | Reuse M09 approval and overlap policy |
| TEP-F-019 | Own request history |
| TEP-F-020 | Reuse M05 validation |
| TEP-F-021 | Revoke session per M05 |

## Common behavior

Filters use authorized academic combinations and explicit scope; cascading changes clear invalid dependent selections. No automatic widening to all schools or all students. Read-only automatic values are not editable. Exact fields, page/dialog placements, report columns and state-transition rules require Steps 04–10.

## Page field and output cross-reference
| Page | Input IDs | Output ID |
| --- | --- | --- |
| TEP-P-01 | TEP-IN-001, TEP-IN-002, TEP-IN-003, TEP-IN-004 | TEP-OUT-001 |
| TEP-P-02 | TEP-IN-005, TEP-IN-006, TEP-IN-007 | TEP-OUT-002 |
| TEP-P-03 | TEP-IN-008, TEP-IN-009, TEP-IN-010, TEP-IN-011, TEP-IN-012, TEP-IN-013 | TEP-OUT-003 |
| TEP-P-04 | TEP-IN-014, TEP-IN-015, TEP-IN-016, TEP-IN-017, TEP-IN-018 | TEP-OUT-004 |
| TEP-P-05 | TEP-IN-019, TEP-IN-020, TEP-IN-021, TEP-IN-022, TEP-IN-023 | TEP-OUT-005 |

