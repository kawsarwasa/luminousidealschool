# M14-09 — UI UX Wireframe | Manual Class Routine

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Page wireframes (textual design)
Original dashboard/public HTML/CSS cascade and SVG logo remain authoritative; blue/navy/red/gold, existing typography and shell; preserve mobile drawer and responsiveness. Not rendered screenshots.

### MR-P-01 — Routine versions

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Version table + effective range drawer
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Year, version state, effective date, authorized class scope. **Actions:** Create, clone, inspect, archive. **Primary work area:** Version list and historical/current distinction.

**Field candidates:** MR-IN-001, MR-IN-002, MR-IN-003, MR-IN-004, MR-IN-005, MR-IN-006, MR-CTX-001, MR-CTX-002, MR-CTX-003, MR-CTX-004. **Outputs:** MR-OUT-001, MR-OUT-002, MR-OUT-003, MR-OUT-004, MR-OUT-005.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### MR-P-02 — Period calendar

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Weekday tabs + period/time matrix
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Version, shift, weekday, period type. **Actions:** Read configuration, inspect snapshot. **Primary work area:** Period time, breaks and working days.

**Field candidates:** MR-IN-007, MR-IN-008, MR-IN-009, MR-IN-010, MR-IN-011, MR-CTX-001, MR-CTX-002, MR-CTX-003, MR-CTX-004. **Outputs:** MR-OUT-006, MR-OUT-007, MR-OUT-008.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### MR-P-03 — Routine editor

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Keyboard-editable weekly grid; mobile day list
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Version, class section, shift, weekday, subject. **Actions:** Add, move, replace, remove, lock slot. **Primary work area:** Weekly grid, validation errors, revision.

**Field candidates:** MR-IN-012, MR-IN-013, MR-IN-014, MR-IN-015, MR-IN-016, MR-IN-017, MR-IN-018, MR-IN-019, MR-CTX-001, MR-CTX-002, MR-CTX-003, MR-CTX-004. **Outputs:** MR-OUT-009, MR-OUT-010, MR-OUT-011, MR-OUT-012, MR-OUT-013, MR-OUT-014, MR-OUT-015.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### MR-P-04 — Conflict and workload

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Overlap pair table + workload and deficits
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Version, teacher, room, class section. **Actions:** Validate, inspect affected slots. **Primary work area:** Hard issues, workload and eligibility evidence.

**Field candidates:** MR-IN-020, MR-IN-021, MR-CTX-001, MR-CTX-002, MR-CTX-003, MR-CTX-004. **Outputs:** MR-OUT-016, MR-OUT-017, MR-OUT-018, MR-OUT-019, MR-OUT-020.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### MR-P-05 — Review and publish

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Review diff + publication confirmation
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Version, revision, status. **Actions:** Submit, return, approve, publish. **Primary work area:** Review fingerprint, effective scope and publication receipt.

**Field candidates:** MR-IN-022, MR-IN-023, MR-CTX-001, MR-CTX-002, MR-CTX-003, MR-CTX-004. **Outputs:** MR-OUT-021, MR-OUT-022, MR-OUT-023.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### MR-P-06 — Substitutions and exceptions

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Dated occurrence and replacement drawer
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Date, teacher, class section, status. **Actions:** Create exception, review, approve. **Primary work area:** Effective exception and impact.

**Field candidates:** MR-IN-024, MR-IN-025, MR-IN-026, MR-CTX-001, MR-CTX-002, MR-CTX-003, MR-CTX-004. **Outputs:** MR-OUT-024, MR-OUT-025, MR-OUT-026.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### MR-P-07 — Published routine and reports

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Published class/teacher/room grid + PDF
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Date, class, teacher, room, shift. **Actions:** Read, filter, PDF, print. **Primary work area:** Approved projection, effective version, workload.

**Field candidates:** MR-IN-027, MR-IN-028, MR-IN-029, MR-CTX-001, MR-CTX-002, MR-CTX-003, MR-CTX-004. **Outputs:** MR-OUT-027, MR-OUT-028, MR-OUT-029.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

## Proposed dialog register
| Dialog ID | Function | Page | Purpose | Exact input context | Confirmation guard |
| --- | --- | --- | --- | --- | --- |
| MR-DLG-001 | MR-F-002 | MR-P-01 | Create routine draft | name; year; effective from/to; authorized scope; fields: MR-IN-001, MR-IN-002, MR-IN-003, MR-IN-004, MR-IN-006 | Validate date range within M04 year; no active publication created |
| MR-DLG-002 | MR-F-003 | MR-P-01 | Clone version | source version; target effective date; new name/version; fields: MR-IN-005, MR-IN-001, MR-IN-003, MR-IN-004, MR-IN-006 | Source immutable; copy eligible snapshot only; revalidate target |
| MR-DLG-003 | MR-F-005 | MR-P-01 | Archive unused draft | draft ID; reason; expected revision; fields: MR-IN-005 | Protect reviewed/published/referenced records |
| MR-DLG-004 | MR-F-010 | MR-P-03 | Add slot | section; period; subject; teacher; room; fields: MR-IN-005, MR-IN-012, MR-IN-013, MR-IN-014, MR-IN-015, MR-IN-016, MR-IN-017, MR-IN-018 | Effective assignment, availability, no leave, hard constraints |
| MR-DLG-005 | MR-F-013 | MR-P-03 | Remove draft slot | slot; reason; revision; fields: MR-IN-005, MR-IN-019 | Unreviewed editable version only; no published deletes |
| MR-DLG-006 | MR-F-021 | MR-P-05 | Submit routine for review | draft revision; scope; validation fingerprint; fields: MR-IN-005, MR-IN-023 | Hard issues block submission; review bound to exact revision |
| MR-DLG-007 | MR-F-022 | MR-P-05 | Return or approve review | review ID; decision; reason; fields: MR-IN-005, MR-IN-022, MR-IN-023 | M05 scoped authority, no default self approval |
| MR-DLG-008 | MR-F-023 | MR-P-05 | Publish approved version | approved revision; effective range; operation ID; fields: MR-IN-005, MR-IN-003, MR-IN-004, MR-IN-006, MR-IN-023 | Serialize overlapping scope; revalidate dependencies; immutable published grid |
| MR-DLG-009 | MR-F-024 | MR-P-06 | Propose dated substitution | slot; date; replacement; reason; fields: MR-IN-005, MR-IN-019, MR-IN-024, MR-IN-025, MR-IN-026 | Exact occurrence and eligible replacement; no base slot mutation |
| MR-DLG-010 | MR-F-025 | MR-P-06 | Review substitution | exception; revision; decision; fields: MR-IN-024, MR-IN-022, MR-IN-026 | Revalidate cross-room/teacher conflicts and workload |
| MR-DLG-011 | MR-F-026 | MR-P-06 | Apply approved exception | approved exception; operation ID; fields: MR-IN-024, MR-IN-026 | One effective exception per slot/date; retry idempotent |
| MR-DLG-012 | MR-F-027 | MR-P-07 | View effective routine | date; class/teacher/room/shift; fields: MR-IN-027, MR-IN-028 | Unpublished versions invisible to public/portal |
| MR-DLG-013 | MR-F-028 | MR-P-07 | Export routine PDF/print | authorized view; exact version/date; format; fields: MR-IN-005, MR-IN-027, MR-IN-028, MR-IN-029 | Private scope enforced; original design and Bengali text |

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

