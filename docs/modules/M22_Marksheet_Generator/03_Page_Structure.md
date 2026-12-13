> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M22-03 — Page Structure and Filter Applicability | Marksheet Generator

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

## Page sections

### MS-P-01 — Marksheet selection

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| MS-P-01-S01 | Context and filters | year; exam; class; section; result version | Scope derived from permission/identity; user selection cannot broaden scope. |
| MS-P-01-S02 | Source records / current revision | M22 issue service | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| MS-P-01-S03 | Action workspace | MS-F-001, MS-F-002, MS-F-003 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| MS-P-01-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| MS-F-001 | No draft result; office eligibility differs from portal publication |
| MS-F-002 | Exact candidate and approved result revision |
| MS-F-003 | Authorized scope and explicit selection |

### MS-P-02 — Template and preview

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| MS-P-02-S01 | Context and filters | template version; language; issue date | Scope derived from permission/identity; user selection cannot broaden scope. |
| MS-P-02-S02 | Source records / current revision | M22 preview with M04 | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| MS-P-02-S03 | Action workspace | MS-F-004, MS-F-005, MS-F-006, MS-F-007 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| MS-P-02-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| MS-F-004 | Pinned template family/version and allowed document type |
| MS-F-005 | Effective dates and permitted document type |
| MS-F-006 | Show exact approved result and document data, no recalculation |
| MS-F-007 | Missing fields or signatory blocks issue |

### MS-P-03 — Issuance

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| MS-P-03-S01 | Context and filters | year; exam; class; batch | Scope derived from permission/identity; user selection cannot broaden scope. |
| MS-P-03-S02 | Source records / current revision | M22 issue service | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| MS-P-03-S03 | Action workspace | MS-F-008, MS-F-009, MS-F-010, MS-F-011, MS-F-012 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| MS-P-03-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| MS-F-008 | Unique document number and immutable snapshot |
| MS-F-009 | Validate all selected records and idempotent operation |
| MS-F-010 | Use pinned snapshot and template |
| MS-F-011 | Do not allocate another issue number |
| MS-F-012 | Private per-request permission |

### MS-P-04 — History and revision

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| MS-P-04-S01 | Context and filters | year; exam; class; document number; status | Scope derived from permission/identity; user selection cannot broaden scope. |
| MS-P-04-S02 | Source records / current revision | M22 revision service | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| MS-P-04-S03 | Action workspace | MS-F-013, MS-F-014, MS-F-015, MS-F-016 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| MS-P-04-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| MS-F-013 | Filter approved access |
| MS-F-014 | Reason and original version required |
| MS-F-015 | Supersede old without overwrite |
| MS-F-016 | Published result, own record and current access |

## Common behavior

Filters use authorized academic combinations and explicit scope; cascading changes clear invalid dependent selections. No automatic widening to all schools or all students. Read-only automatic values are not editable. Exact fields, page/dialog placements, report columns and state-transition rules require Steps 04–10.

## Page field and output cross-reference
| Page | Input IDs | Output ID |
| --- | --- | --- |
| MS-P-01 | MS-IN-001, MS-IN-002, MS-IN-003, MS-IN-004 | MS-OUT-001 |
| MS-P-02 | MS-IN-005, MS-IN-006, MS-IN-007, MS-IN-008, MS-IN-009, MS-IN-010 | MS-OUT-002 |
| MS-P-03 | MS-IN-011, MS-IN-012, MS-IN-013, MS-IN-014, MS-IN-015, MS-IN-016 | MS-OUT-003 |
| MS-P-04 | MS-IN-017, MS-IN-018, MS-IN-019, MS-IN-020, MS-IN-021 | MS-OUT-004 |

