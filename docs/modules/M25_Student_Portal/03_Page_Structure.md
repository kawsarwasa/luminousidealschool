> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M25-03 — Page Structure and Filter Applicability | Student Portal

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

## Page sections

### STP-P-01 — Student dashboard and profile

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| STP-P-01-S01 | Context and filters | own identity; authorized academic year | Scope derived from permission/identity; user selection cannot broaden scope. |
| STP-P-01-S02 | Source records / current revision | M05/M06 portal facade | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| STP-P-01-S03 | Action workspace | STP-F-001, STP-F-002, STP-F-003, STP-F-004 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| STP-P-01-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| STP-F-001 | Reuse M05, server-resolve linked student identity |
| STP-F-002 | Deny arbitrary student ID |
| STP-F-003 | Own immutable enrollment records |
| STP-F-004 | Exact enrollment and subject list |

### STP-P-02 — Learning information

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| STP-P-02-S01 | Context and filters | own enrollment; year; date | Scope derived from permission/identity; user selection cannot broaden scope. |
| STP-P-02-S02 | Source records / current revision | M13/M14/M02 shared read | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| STP-P-02-S03 | Action workspace | STP-F-005, STP-F-006, STP-F-007 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| STP-P-02-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| STP-F-005 | Current approved version for own section |
| STP-F-006 | Applicable class/subject/medium only |
| STP-F-007 | Published and audience-appropriate |

### STP-P-03 — Examination

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| STP-P-03-S01 | Context and filters | own enrollment; exam | Scope derived from permission/identity; user selection cannot broaden scope. |
| STP-P-03-S02 | Source records / current revision | M20/M23/M24 shared read | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| STP-P-03-S03 | Action workspace | STP-F-008, STP-F-009, STP-F-010 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| STP-P-03-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| STP-F-008 | Own eligible candidate and published schedule |
| STP-F-009 | Own issue and current valid access |
| STP-F-010 | Only own seat from published plan |

### STP-P-04 — Results

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| STP-P-04-S01 | Context and filters | own enrollment; exam; published version | Scope derived from permission/identity; user selection cannot broaden scope. |
| STP-P-04-S02 | Source records / current revision | M21/M22 shared read | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| STP-P-04-S03 | Action workspace | STP-F-011, STP-F-012, STP-F-013 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| STP-P-04-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| STP-F-011 | Own result only after publication |
| STP-F-012 | Own approved issue tied to published result |
| STP-F-013 | Historical own published version according to access policy |

### STP-P-05 — Account preferences

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| STP-P-05-S01 | Context and filters | own account; language | Scope derived from permission/identity; user selection cannot broaden scope. |
| STP-P-05-S02 | Source records / current revision | M05 shared account service | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| STP-P-05-S03 | Action workspace | STP-F-014, STP-F-015, STP-F-016 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| STP-P-05-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| STP-F-014 | Current password and M05 policy |
| STP-F-015 | Supported preference only |
| STP-F-016 | Invalidate current session per M05 policy |

## Common behavior

Filters use authorized academic combinations and explicit scope; cascading changes clear invalid dependent selections. No automatic widening to all schools or all students. Read-only automatic values are not editable. Exact fields, page/dialog placements, report columns and state-transition rules require Steps 04–10.

## Page field and output cross-reference
| Page | Input IDs | Output ID |
| --- | --- | --- |
| STP-P-01 | STP-IN-001, STP-IN-002, STP-IN-003, STP-IN-004 | STP-OUT-001 |
| STP-P-02 | STP-IN-005, STP-IN-006, STP-IN-007, STP-IN-008 | STP-OUT-002 |
| STP-P-03 | STP-IN-009, STP-IN-010, STP-IN-011, STP-IN-012 | STP-OUT-003 |
| STP-P-04 | STP-IN-013, STP-IN-014, STP-IN-015, STP-IN-016 | STP-OUT-004 |
| STP-P-05 | STP-IN-017, STP-IN-018, STP-IN-019, STP-IN-020, STP-IN-021, STP-IN-022 | STP-OUT-005 |

