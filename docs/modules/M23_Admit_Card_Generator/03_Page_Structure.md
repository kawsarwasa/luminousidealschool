> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M23-03 — Page Structure and Filter Applicability | Admit Card Generator

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

## Page sections

### AD-P-01 — Candidate selection

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| AD-P-01-S01 | Context and filters | year; exam; class; section; eligibility | Scope derived from permission/identity; user selection cannot broaden scope. |
| AD-P-01-S02 | Source records / current revision | M23 issue service | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| AD-P-01-S03 | Action workspace | AD-F-001, AD-F-002, AD-F-003 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| AD-P-01-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| AD-F-001 | M20 eligibility and published schedule only |
| AD-F-002 | Exact candidate and exam roll |
| AD-F-003 | Authorized roster and explicit selection |

### AD-P-02 — Template and preview

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| AD-P-02-S01 | Context and filters | template version; language; issue date | Scope derived from permission/identity; user selection cannot broaden scope. |
| AD-P-02-S02 | Source records / current revision | M23 preview with M04 | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| AD-P-02-S03 | Action workspace | AD-F-004, AD-F-005, AD-F-006, AD-F-007, AD-F-008 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| AD-P-02-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| AD-F-004 | Pin version and document type |
| AD-F-005 | Effective date and permission |
| AD-F-006 | Authorized instructions and pinned schedule, no fabricated timing |
| AD-F-007 | Name/photo/exam roll and schedule match source |
| AD-F-008 | Ineligible or stale schedule blocks issue |

### AD-P-03 — Issue and print

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| AD-P-03-S01 | Context and filters | year; exam; class; batch | Scope derived from permission/identity; user selection cannot broaden scope. |
| AD-P-03-S02 | Source records / current revision | M23 issue service | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| AD-P-03-S03 | Action workspace | AD-F-009, AD-F-010, AD-F-011, AD-F-012 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| AD-P-03-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| AD-F-009 | Unique document number and immutable candidate/schedule snapshot |
| AD-F-010 | Validate entire selected set, idempotent issuance |
| AD-F-011 | Retry same pinned issue, no duplicate |
| AD-F-012 | Private file authorization |

### AD-P-04 — History and reissue

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| AD-P-04-S01 | Context and filters | year; exam; document number; status | Scope derived from permission/identity; user selection cannot broaden scope. |
| AD-P-04-S02 | Source records / current revision | M23 revision service | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| AD-P-04-S03 | Action workspace | AD-F-013, AD-F-014, AD-F-015, AD-F-016, AD-F-017 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| AD-P-04-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| AD-F-013 | Authorized candidate list only |
| AD-F-014 | Old artifact remains unchanged and affected cards flagged |
| AD-F-015 | Original issue and reason required |
| AD-F-016 | Explicit new issue and old status history |
| AD-F-017 | Own eligible card and published schedule policy |

## Common behavior

Filters use authorized academic combinations and explicit scope; cascading changes clear invalid dependent selections. No automatic widening to all schools or all students. Read-only automatic values are not editable. Exact fields, page/dialog placements, report columns and state-transition rules require Steps 04–10.

## Page field and output cross-reference
| Page | Input IDs | Output ID |
| --- | --- | --- |
| AD-P-01 | AD-IN-001, AD-IN-002, AD-IN-003, AD-IN-004 | AD-OUT-001 |
| AD-P-02 | AD-IN-005, AD-IN-006, AD-IN-007, AD-IN-008, AD-IN-009, AD-IN-010, AD-IN-011 | AD-OUT-002 |
| AD-P-03 | AD-IN-012, AD-IN-013, AD-IN-014, AD-IN-015, AD-IN-016 | AD-OUT-003 |
| AD-P-04 | AD-IN-017, AD-IN-018, AD-IN-019, AD-IN-020, AD-IN-021 | AD-OUT-004 |

