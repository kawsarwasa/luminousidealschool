# M19-09 — UI UX Wireframe | Automatic Question Generator

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Page wireframes (textual design)
Original dashboard/public HTML/CSS cascade and SVG logo remain authoritative; blue/navy/red/gold, existing typography and shell; preserve mobile drawer and responsiveness. Not rendered screenshots.

### AG-P-01 — Blueprint versions

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Blueprint version register
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Class, subject, state, version. **Actions:** Create, clone, inspect. **Primary work area:** Blueprint list, immutable approved versions.

**Field candidates:** AG-IN-001, AG-IN-002, AG-IN-003, AG-IN-004, AG-IN-005, AG-CTX-001, AG-CTX-002, AG-CTX-003, AG-CTX-004. **Outputs:** AG-OUT-001, AG-OUT-002, AG-OUT-003, AG-OUT-004.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### AG-P-02 — Blueprint rule builder

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Section targets + quota table
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Section, chapter/topic, difficulty, marks. **Actions:** Set counts and distributions. **Primary work area:** Typed validated rules and coverage.

**Field candidates:** AG-IN-006, AG-IN-007, AG-IN-008, AG-IN-009, AG-IN-010, AG-IN-011, AG-IN-012, AG-IN-013, AG-IN-014, AG-IN-015, AG-IN-016, AG-IN-017, AG-CTX-001, AG-CTX-002, AG-CTX-003, AG-CTX-004. **Outputs:** AG-OUT-005, AG-OUT-006, AG-OUT-007, AG-OUT-008.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### AG-P-03 — Generation setup

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Exact exam/eligible pool readiness + exclusions
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Exam subject, blueprint, scope, exclusions, set count. **Actions:** Select, preview availability. **Primary work area:** Pinned inputs, eligible pool, missing data.

**Field candidates:** AG-IN-018, AG-IN-019, AG-IN-020, AG-CTX-001, AG-CTX-002, AG-CTX-003, AG-CTX-004. **Outputs:** AG-OUT-009, AG-OUT-010, AG-OUT-011, AG-OUT-012.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### AG-P-04 — Locked questions and set options

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Fixed rows and set/shuffle policies
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Source paper, section, set, lock, shuffle. **Actions:** Select locks, configure sets. **Primary work area:** Fixed selection and option-order policy.

**Field candidates:** AG-IN-021, AG-IN-022, AG-IN-023, AG-IN-024, AG-CTX-001, AG-CTX-002, AG-CTX-003, AG-CTX-004. **Outputs:** AG-OUT-013, AG-OUT-014, AG-OUT-015.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### AG-P-05 — Generation jobs

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Job timeline + diagnostic outcome
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Job, state, date, scope. **Actions:** Generate, inspect, cancel if supported. **Primary work area:** Lifecycle/solver status, seed/version.

**Field candidates:** AG-IN-025, AG-IN-026, AG-IN-027, AG-IN-028, AG-CTX-001, AG-CTX-002, AG-CTX-003, AG-CTX-004. **Outputs:** AG-OUT-016, AG-OUT-017, AG-OUT-018, AG-OUT-019, AG-OUT-020.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### AG-P-06 — Generated draft review

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Per-set candidate diff + M18 import
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Set, section, candidate. **Actions:** Compare, import via M18, regenerate/replace. **Primary work area:** Candidate, M18 draft and differences.

**Field candidates:** AG-IN-029, AG-IN-030, AG-CTX-001, AG-CTX-002, AG-CTX-003, AG-CTX-004. **Outputs:** AG-OUT-021, AG-OUT-022, AG-OUT-023, AG-OUT-024.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### AG-P-07 — Compliance and shortage

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Coverage, shortage and overlap tables
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Job, constraint, chapter, difficulty. **Actions:** Inspect, report. **Primary work area:** Exact totals, shortages, distribution and diagnostics.

**Field candidates:** AG-IN-031, AG-CTX-001, AG-CTX-002, AG-CTX-003, AG-CTX-004. **Outputs:** AG-OUT-025, AG-OUT-026, AG-OUT-027, AG-OUT-028.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### AG-P-08 — Approval/export handoff

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ M18 readiness and review handoff
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** M18 draft, state. **Actions:** Revalidate, submit to M18. **Primary work area:** Review reference and approved artifact access.

**Field candidates:** AG-IN-032, AG-CTX-001, AG-CTX-002, AG-CTX-003, AG-CTX-004. **Outputs:** AG-OUT-029, AG-OUT-030.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

## Proposed dialog register
| Dialog ID | Function | Page | Purpose | Exact input context | Confirmation guard |
| --- | --- | --- | --- | --- | --- |
| AG-DLG-001 | AG-F-002 | AG-P-01 | Create blueprint draft | name; class; subject; version; fields: AG-IN-001, AG-IN-002, AG-IN-003, AG-IN-004, AG-IN-005 | M12 applicability; no fake exam row |
| AG-DLG-002 | AG-F-003 | AG-P-01 | Clone blueprint version | source version; new version; fields: AG-IN-019, AG-IN-005 | Approved immutable; new validation |
| AG-DLG-003 | AG-F-004 | AG-P-01 | Review blueprint lifecycle | revision; decision; reason; fields: AG-IN-019, AG-IN-005 | Human authorized approval, no self approval default |
| AG-DLG-004 | AG-F-017 | AG-P-05 | Request generation job | snapshot; operation ID; fields: AG-IN-027 | Idempotent; no synthetic question generation |
| AG-DLG-005 | AG-F-019 | AG-P-05 | Request cancellation | job; reason; fields: AG-IN-027 | No partially approved paper |
| AG-DLG-006 | AG-F-021 | AG-P-06 | Import draft via M18 | candidate hash; job; operation ID; fields: AG-IN-027, AG-IN-029 | Same owner service; atomic policy explicit |
| AG-DLG-007 | AG-F-022 | AG-P-06 | Regenerate unlocked selection | source candidate/draft; locked IDs; scope; fields: AG-IN-023, AG-IN-027, AG-IN-032 | Preserve fixed items and out-of-scope rows |
| AG-DLG-008 | AG-F-023 | AG-P-06 | Replace selected item | draft question; approved eligible replacement; fields: AG-IN-030, AG-IN-032 | Revalidate entire blueprint constraints and paper totals |
| AG-DLG-009 | AG-F-028 | AG-P-07 | Export diagnostic report | job; authorized scope; fields: AG-IN-027, AG-IN-031 | No question answers in ordinary diagnostics |
| AG-DLG-010 | AG-F-030 | AG-P-08 | Submit through M18 | draft ID; current revision; fields: AG-IN-032 | M18 approval and export only; no separate published paper |

## Reusable components
| Component | Behavior |
| --- | --- |
| Academic context cascade | Authoritative scoped IDs; reset invalid downstream selections |
| Version/revision badge | Distinguish draft, approved, archived and stale source |
| Validation issue panel | Show affected object, severity, rule, correction action |
| Confirmation dialog | Explicit object and effect; keyboard focus return; no silent destructive action |
| Scoped picker | Server-filtered search, stable paging, no unauthorized counts |
| Private artifact action | Permission recheck, render state, retry without duplicate record |
| Audit/review timeline | Redact private details; append-only evidence |
| Accessible editable table/grid | Keyboard controls, labels, alternative mobile list |

