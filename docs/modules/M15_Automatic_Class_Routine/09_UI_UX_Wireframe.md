# M15-09 — UI UX Wireframe | Automatic Class Routine

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Page wireframes (textual design)
Original dashboard/public HTML/CSS cascade and SVG logo remain authoritative; blue/navy/red/gold, existing typography and shell; preserve mobile drawer and responsiveness. Not rendered screenshots.

### AR-P-01 — Generation workspace

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Scope picker + readiness checklist
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Year, authorized class sections, source draft. **Actions:** Select scope, preview inputs. **Primary work area:** Input readiness and provenance.

**Field candidates:** AR-IN-001, AR-IN-002, AR-IN-003, AR-IN-004, AR-IN-005, AR-IN-006, AR-IN-007, AR-CTX-001, AR-CTX-002, AR-CTX-003, AR-CTX-004. **Outputs:** AR-OUT-001, AR-OUT-002, AR-OUT-003, AR-OUT-004, AR-OUT-005.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### AR-P-02 — Constraint configuration

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Typed hard/soft rule editor
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Year, constraint family, hard/soft. **Actions:** Configure allowed rules, inspect priorities. **Primary work area:** Typed constraints and policy gaps.

**Field candidates:** AR-IN-008, AR-IN-009, AR-IN-010, AR-IN-011, AR-IN-012, AR-IN-013, AR-IN-014, AR-IN-015, AR-CTX-001, AR-CTX-002, AR-CTX-003, AR-CTX-004. **Outputs:** AR-OUT-006, AR-OUT-007, AR-OUT-008, AR-OUT-009.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### AR-P-03 — Fixed and locked slots

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Fixed-slot table + conflict inspector
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Source version, class, teacher, room. **Actions:** Inspect, select fixed slots. **Primary work area:** Validated locked set.

**Field candidates:** AR-IN-016, AR-CTX-001, AR-CTX-002, AR-CTX-003, AR-CTX-004. **Outputs:** AR-OUT-010, AR-OUT-011.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### AR-P-04 — Generation jobs

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Job timeline + distinct solver status
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Year, state, request time. **Actions:** Start, inspect, cancel if supported. **Primary work area:** Job status, solver outcome, immutable inputs.

**Field candidates:** AR-IN-017, AR-IN-018, AR-IN-019, AR-CTX-001, AR-CTX-002, AR-CTX-003, AR-CTX-004. **Outputs:** AR-OUT-012, AR-OUT-013, AR-OUT-014, AR-OUT-015, AR-OUT-016.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### AR-P-05 — Draft schedule and adjustment

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Source/candidate diff + owner apply confirmation
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Result draft, scope, weekday. **Actions:** Compare, apply via M14, regenerate. **Primary work area:** Proposed slots and differences.

**Field candidates:** AR-IN-020, AR-IN-021, AR-IN-022, AR-CTX-001, AR-CTX-002, AR-CTX-003, AR-CTX-004. **Outputs:** AR-OUT-017, AR-OUT-018, AR-OUT-019, AR-OUT-020.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### AR-P-06 — Diagnostics and workload

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Unassigned and workload tables
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Job, constraint, affected scope. **Actions:** Inspect, export authorized report. **Primary work area:** Shortage/conflict, unassigned lessons, workload.

**Field candidates:** AR-IN-023, AR-CTX-001, AR-CTX-002, AR-CTX-003, AR-CTX-004. **Outputs:** AR-OUT-021, AR-OUT-022, AR-OUT-023, AR-OUT-024.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### AR-P-07 — Review handoff

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Current-source recheck + M14 submit
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Result version, revision, readiness. **Actions:** Validate, submit to M14. **Primary work area:** M14 review reference only.

**Field candidates:** AR-IN-024, AR-CTX-001, AR-CTX-002, AR-CTX-003, AR-CTX-004. **Outputs:** AR-OUT-025, AR-OUT-026.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

## Proposed dialog register
| Dialog ID | Function | Page | Purpose | Exact input context | Confirmation guard |
| --- | --- | --- | --- | --- | --- |
| AR-DLG-001 | AR-F-013 | AR-P-04 | Request generation | snapshot; operation ID; fields: AR-IN-018 | Authorized idempotent job; no duplicate result on retry |
| AR-DLG-002 | AR-F-015 | AR-P-04 | Request cancellation | job; reason; revision; fields: AR-IN-018 | Cooperative cancellation if supported; no partial publication |
| AR-DLG-003 | AR-F-018 | AR-P-05 | Create result draft via M14 | job; candidate hash; operation ID; fields: AR-IN-018, AR-IN-020 | No direct alternate slot ownership; atomic/idempotent |
| AR-DLG-004 | AR-F-019 | AR-P-05 | Regenerate selected scope | existing draft; unlocked scope; fixed slots; fields: AR-IN-004, AR-IN-016, AR-IN-021, AR-IN-024 | Out-of-scope and locked slots preserved |
| AR-DLG-005 | AR-F-024 | AR-P-06 | Export diagnostics | job; authorized scope; fields: AR-IN-018, AR-IN-023 | No private inputs outside permitted scope |
| AR-DLG-006 | AR-F-026 | AR-P-07 | Submit to M14 review | result draft; current revision; fields: AR-IN-024 | M15 never publishes; M14 owns approval/publication |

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

