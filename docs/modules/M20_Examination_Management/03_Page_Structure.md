> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M20-03 — Page Structure and Filter Applicability | Examination Management

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

## Page sections

### EX-P-01 — Exam setup

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| EX-P-01-S01 | Context and filters | academic year; exam type; status | Scope derived from permission/identity; user selection cannot broaden scope. |
| EX-P-01-S02 | Source records / current revision | M20 exam setup | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| EX-P-01-S03 | Action workspace | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| EX-P-01-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| EX-F-001 | Unique school type and referenced type archive only |
| EX-F-002 | Require year and date range, valid authorized academic scope |
| EX-F-003 | Reuse M12 combinations and pin scope |
| EX-F-004 | Component maxima sum exactly to full marks and approved grading/pass versions |
| EX-F-005 | Pin exact M13 syllabus subject and year |
| EX-F-006 | Return authorized exact exam subject, duration, marks, syllabus and revision to M18/M19 |

### EX-P-02 — Exam timetable

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| EX-P-02-S01 | Context and filters | year; exam; class; date; shift | Scope derived from permission/identity; user selection cannot broaden scope. |
| EX-P-02-S02 | Source records / current revision | M20 scheduling | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| EX-P-02-S03 | Action workspace | EX-F-007, EX-F-008, EX-F-009, EX-F-010, EX-F-011 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| EX-P-02-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| EX-F-007 | Validate real date/time interval and participant/resource overlap |
| EX-F-008 | Require explicit constraints and report unresolved or infeasible without publication |
| EX-F-009 | Detect candidate, room and duty clashes |
| EX-F-010 | Approval and immutable revision, only valid complete schedule |
| EX-F-011 | New revision and identify affected admit cards/seat plans |

### EX-P-03 — Candidates and exam rolls

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| EX-P-03-S01 | Context and filters | year; exam; class; section; eligibility | Scope derived from permission/identity; user selection cannot broaden scope. |
| EX-P-03-S02 | Source records / current revision | M20 candidate service with M06 | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| EX-P-03-S03 | Action workspace | EX-F-012, EX-F-013, EX-F-014, EX-F-015, EX-F-016 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| EX-P-03-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| EX-F-012 | Use historical enrollment and configured eligibility |
| EX-F-013 | Atomic idempotent creation without duplicate candidate |
| EX-F-014 | Unique exam roll in approved exam scope |
| EX-F-015 | Use M06/M12 subject enrollment and exact exam subjects |
| EX-F-016 | Reasoned revision, preserve historical records |

### EX-P-04 — Paper and duties

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| EX-P-04-S01 | Context and filters | year; exam; subject; room; duty date | Scope derived from permission/identity; user selection cannot broaden scope. |
| EX-P-04-S02 | Source records / current revision | M20 paper and duty service with M18/M07 | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| EX-P-04-S03 | Action workspace | EX-F-017, EX-F-018, EX-F-019, EX-F-020 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| EX-P-04-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| EX-F-017 | Pin approved matching paper and exact version, no answer-key leakage |
| EX-F-018 | Authorized M12 classroom and capacity |
| EX-F-019 | Eligible staff, no real-time overlap |
| EX-F-020 | Scoped lists and confidential link permission |

### EX-P-05 — Marks workspace

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| EX-P-05-S01 | Context and filters | year; exam; class; section; subject; component | Scope derived from permission/identity; user selection cannot broaden scope. |
| EX-P-05-S02 | Source records / current revision | M20 marks service | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| EX-P-05-S03 | Action workspace | EX-F-021, EX-F-022, EX-F-023, EX-F-024, EX-F-025 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| EX-P-05-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| EX-F-021 | Authorized assigned teacher, Decimal 0..component max |
| EX-F-022 | Validate every row with stable candidate and component identity |
| EX-F-023 | Preview errors, reject invalid selected batch, idempotent confirm |
| EX-F-024 | Absent, missing, withheld and numeric zero remain distinct |
| EX-F-025 | Required component completeness without counting missing as zero |

### EX-P-06 — Marks review and correction

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| EX-P-06-S01 | Context and filters | year; exam; subject; class; approval status | Scope derived from permission/identity; user selection cannot broaden scope. |
| EX-P-06-S02 | Source records / current revision | M20 approval service | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| EX-P-06-S03 | Action workspace | EX-F-026, EX-F-027, EX-F-028, EX-F-029, EX-F-030, EX-F-031 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| EX-P-06-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| EX-F-026 | Check candidates, component bounds and missing required values |
| EX-F-027 | Pin exact revision and content fingerprint |
| EX-F-028 | M05 policy and reviewer scope, immutable approved snapshot |
| EX-F-029 | Reason and original revision required |
| EX-F-030 | New mark revision, audit and downstream result impact |
| EX-F-031 | M21 gets exact hash/version, no draft marks |

### EX-P-07 — Examination reports

| Section ID | Purpose | Data/control | Behavior |
| --- | --- | --- | --- |
| EX-P-07-S01 | Context and filters | year; exam; class; subject; status | Scope derived from permission/identity; user selection cannot broaden scope. |
| EX-P-07-S02 | Source records / current revision | M20 reporting | Display source ID/version, authorized rows and status; dependency unavailable explicit. |
| EX-P-07-S03 | Action workspace | EX-F-032, EX-F-033, EX-F-034 | Only applicable actions shown; server rechecks all; field IDs mapped in Step 04. |
| EX-P-07-S04 | Outcome and feedback | Status, validation, empty, loading, error, forbidden, conflict | Show source-specific failure; prevent duplicate action; no false success. |

| Function | Specific outcome / validation |
| --- | --- |
| EX-F-032 | Authorized source rows only |
| EX-F-033 | Counts match source snapshot and state |
| EX-F-034 | PDF/Excel filtered and access rechecked |

## Common behavior

Filters use authorized academic combinations and explicit scope; cascading changes clear invalid dependent selections. No automatic widening to all schools or all students. Read-only automatic values are not editable. Exact fields, page/dialog placements, report columns and state-transition rules require Steps 04–10.

## Page field and output cross-reference
| Page | Input IDs | Output ID |
| --- | --- | --- |
| EX-P-01 | EX-IN-001, EX-IN-002, EX-IN-003, EX-IN-004, EX-IN-005, EX-IN-006, EX-IN-007, EX-IN-008, EX-IN-009, EX-IN-010, EX-IN-011, EX-IN-012, EX-IN-013, EX-IN-014, EX-IN-015, EX-IN-016, EX-IN-017, EX-IN-018, EX-IN-019, EX-IN-020, EX-IN-021 | EX-OUT-001 |
| EX-P-02 | EX-IN-022, EX-IN-023, EX-IN-024, EX-IN-025, EX-IN-026, EX-IN-027, EX-IN-028, EX-IN-029, EX-IN-030 | EX-OUT-002 |
| EX-P-03 | EX-IN-031, EX-IN-032, EX-IN-033, EX-IN-034, EX-IN-035, EX-IN-036 | EX-OUT-003 |
| EX-P-04 | EX-IN-037, EX-IN-038, EX-IN-039, EX-IN-040, EX-IN-041, EX-IN-042, EX-IN-043 | EX-OUT-004 |
| EX-P-05 | EX-IN-044, EX-IN-045, EX-IN-046, EX-IN-047, EX-IN-048, EX-IN-049, EX-IN-050, EX-IN-051 | EX-OUT-005 |
| EX-P-06 | EX-IN-052, EX-IN-053, EX-IN-054, EX-IN-055, EX-IN-056, EX-IN-057 | EX-OUT-006 |
| EX-P-07 | EX-IN-058, EX-IN-059, EX-IN-060, EX-IN-061 | EX-OUT-007 |

