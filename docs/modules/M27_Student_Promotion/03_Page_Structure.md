> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M27-03 — Page Structure and Filter Applicability | Student Promotion

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

## Page sections

### PR-P-01 — Promotion setup

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| PR-P-01-S01 | Context and filters | source year; target year; source class; batch status | Scope derived from permission/identity; user selection cannot broaden scope. |
| PR-P-01-S02 | Source records / current revision | M27 planning | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| PR-P-01-S03 | Action workspace | PR-F-001, PR-F-002, PR-F-003, PR-F-004 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| PR-P-01-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| PR-F-001 | Target year later, source/target distinct |
| PR-F-002 | Authorized M12 target combinations |
| PR-F-003 | Explicit approved sequence, no implicit active-year switch |
| PR-F-004 | M21 published source revision only where required |

### PR-P-02 — Candidate review

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| PR-P-02-S01 | Context and filters | source year; source class; decision type | Scope derived from permission/identity; user selection cannot broaden scope. |
| PR-P-02-S02 | Source records / current revision | M27 candidate service | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| PR-P-02-S03 | Action workspace | PR-F-005, PR-F-006, PR-F-007, PR-F-008, PR-F-009 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| PR-P-02-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| PR-F-005 | Apply approved failed/repeat/graduation policy |
| PR-F-006 | Stable source enrollment identity |
| PR-F-007 | Authorized reason required |
| PR-F-008 | Graduation creates no target enrollment |
| PR-F-009 | Explain missing result, mapping or eligibility |

### PR-P-03 — Placement preview

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| PR-P-03-S01 | Context and filters | target year; class; section; shift; group | Scope derived from permission/identity; user selection cannot broaden scope. |
| PR-P-03-S02 | Source records / current revision | M27/M06/M12 | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| PR-P-03-S03 | Action workspace | PR-F-010, PR-F-011, PR-F-012, PR-F-013 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| PR-P-03-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| PR-F-010 | Valid academic combination and capacity |
| PR-F-011 | M12 applicability and M06 service |
| PR-F-012 | No duplicate within approved roll scope |
| PR-F-013 | All selected records, target capacity and version preconditions |

### PR-P-04 — Approval and execution

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| PR-P-04-S01 | Context and filters | source/target year; batch; status | Scope derived from permission/identity; user selection cannot broaden scope. |
| PR-P-04-S02 | Source records / current revision | M27 approval with M06 | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| PR-P-04-S03 | Action workspace | PR-F-014, PR-F-015, PR-F-016, PR-F-017, PR-F-018 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| PR-P-04-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| PR-F-014 | Immutable preview fingerprint |
| PR-F-015 | M05 scoped approval |
| PR-F-016 | Transactional M06 enrollment creation under canonical locks |
| PR-F-017 | Idempotent, no duplicate target enrollment |
| PR-F-018 | Record explicit rollback/exception, no silent partial data |

### PR-P-05 — History and correction

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| PR-P-05-S01 | Context and filters | source/target year; class; student; status | Scope derived from permission/identity; user selection cannot broaden scope. |
| PR-P-05-S02 | Source records / current revision | M27 history with M06 | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| PR-P-05-S03 | Action workspace | PR-F-019, PR-F-020, PR-F-021, PR-F-022, PR-F-023 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| PR-P-05-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| PR-F-019 | Preserve old roll and exam history |
| PR-F-020 | Reason and source revision required |
| PR-F-021 | Use canonical M06 historical correction service |
| PR-F-022 | Counts by recorded outcome |
| PR-F-023 | Permission and filter scope enforced |

## Common behavior

Filters use authorized academic combinations and explicit scope; cascading changes clear invalid dependent selections. No automatic widening to all schools or all students. Read-only automatic values are not editable. Exact fields, page/dialog placements, report columns and state-transition rules require Steps 04–10.

## Page field and output cross-reference
| Page | Input IDs | Output ID |
| --- | --- | --- |
| PR-P-01 | PR-IN-001, PR-IN-002, PR-IN-003, PR-IN-004, PR-IN-005, PR-IN-006, PR-IN-007, PR-IN-008, PR-IN-009 | PR-OUT-001 |
| PR-P-02 | PR-IN-010, PR-IN-011, PR-IN-012, PR-IN-013, PR-IN-014, PR-IN-015 | PR-OUT-002 |
| PR-P-03 | PR-IN-016, PR-IN-017, PR-IN-018, PR-IN-019, PR-IN-020 | PR-OUT-003 |
| PR-P-04 | PR-IN-021, PR-IN-022, PR-IN-023, PR-IN-024, PR-IN-025 | PR-OUT-004 |
| PR-P-05 | PR-IN-026, PR-IN-027, PR-IN-028, PR-IN-029, PR-IN-030 | PR-OUT-005 |

