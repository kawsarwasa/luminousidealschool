> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M21-03 — Page Structure and Filter Applicability | Automatic Result Processing

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

## Page sections

### RP-P-01 — Result preparation

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| RP-P-01-S01 | Context and filters | year; exam; class; marks approval revision | Scope derived from permission/identity; user selection cannot broaden scope. |
| RP-P-01-S02 | Source records / current revision | M21 result processing | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| RP-P-01-S03 | Action workspace | RP-F-001, RP-F-002, RP-F-003, RP-F-004 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| RP-P-01-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| RP-F-001 | Exact approved M20 hash, reject stale or incomplete required input |
| RP-F-002 | Use approved M04 rule revision and M20 components, no hardcoded GPA |
| RP-F-003 | Required assessment state and optional/weighted policy explicitly configured |
| RP-F-004 | Show candidate scope and validation issues |

### RP-P-02 — Calculation workspace

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| RP-P-02-S01 | Context and filters | year; exam; class; batch | Scope derived from permission/identity; user selection cannot broaden scope. |
| RP-P-02-S02 | Source records / current revision | M21 calculation | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| RP-P-02-S03 | Action workspace | RP-F-005, RP-F-006, RP-F-007, RP-F-008, RP-F-009, RP-F-010, RP-F-011 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| RP-P-02-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| RP-F-005 | Decimal total, percent, grade and GP from pinned rules |
| RP-F-006 | Respect each approved component threshold |
| RP-F-007 | Only configured optional treatment, no inferred bonus |
| RP-F-008 | Use exact approved weights, reject invalid profile |
| RP-F-009 | Use pinned rule version and explicit rounding |
| RP-F-010 | Do not map missing or withheld to zero |
| RP-F-011 | Explain affected candidate and missing prerequisite |

### RP-P-03 — Tabulation and analytics

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| RP-P-03-S01 | Context and filters | year; exam; class; subject; batch | Scope derived from permission/identity; user selection cannot broaden scope. |
| RP-P-03-S02 | Source records / current revision | M21 reporting | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| RP-P-03-S03 | Action workspace | RP-F-012, RP-F-013, RP-F-014, RP-F-015, RP-F-016 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| RP-P-03-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| RP-F-012 | Authorized subject/component details |
| RP-F-013 | Match batch snapshot |
| RP-F-014 | Consistent denominator and result states |
| RP-F-015 | Only explicitly authorized tie and ranking policy |
| RP-F-016 | Permission and pinned version enforced |

### RP-P-04 — Review and publication

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| RP-P-04-S01 | Context and filters | year; exam; class; status | Scope derived from permission/identity; user selection cannot broaden scope. |
| RP-P-04-S02 | Source records / current revision | M21 approval and publication | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| RP-P-04-S03 | Action workspace | RP-F-017, RP-F-018, RP-F-019, RP-F-020 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| RP-P-04-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| RP-F-017 | Pin marks and rule fingerprints |
| RP-F-018 | Reviewer policy and immutable approved result |
| RP-F-019 | Explicit permission and publication revision |
| RP-F-020 | Public/portal service sees published only |

### RP-P-05 — Result revisions

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| RP-P-05-S01 | Context and filters | year; exam; class; candidate; revision | Scope derived from permission/identity; user selection cannot broaden scope. |
| RP-P-05-S02 | Source records / current revision | M21 revision service | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| RP-P-05-S03 | Action workspace | RP-F-021, RP-F-022, RP-F-023, RP-F-024, RP-F-025 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| RP-P-05-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| RP-F-021 | New approved M20 marks do not overwrite old result |
| RP-F-022 | Reason and source version required |
| RP-F-023 | Recalculate with explicitly selected approved inputs |
| RP-F-024 | Retain old issued artifacts and audit history |
| RP-F-025 | M22 approved issue vs portal published scope enforced |

## Common behavior

Filters use authorized academic combinations and explicit scope; cascading changes clear invalid dependent selections. No automatic widening to all schools or all students. Read-only automatic values are not editable. Exact fields, page/dialog placements, report columns and state-transition rules require Steps 04–10.

## Page field and output cross-reference
| Page | Input IDs | Output ID |
| --- | --- | --- |
| RP-P-01 | RP-IN-001, RP-IN-002, RP-IN-003, RP-IN-004, RP-IN-005, RP-IN-006 | RP-OUT-001 |
| RP-P-02 | RP-IN-007, RP-IN-008, RP-IN-009, RP-IN-010, RP-IN-011, RP-IN-012 | RP-OUT-002 |
| RP-P-03 | RP-IN-013, RP-IN-014, RP-IN-015, RP-IN-016, RP-IN-017, RP-IN-018 | RP-OUT-003 |
| RP-P-04 | RP-IN-019, RP-IN-020, RP-IN-021, RP-IN-022, RP-IN-023 | RP-OUT-004 |
| RP-P-05 | RP-IN-024, RP-IN-025, RP-IN-026, RP-IN-027, RP-IN-028 | RP-OUT-005 |

