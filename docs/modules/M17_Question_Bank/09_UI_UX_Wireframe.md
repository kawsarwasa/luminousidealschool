# M17-09 — UI UX Wireframe | Question Bank

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Page wireframes (textual design)
Original dashboard/public HTML/CSS cascade and SVG logo remain authoritative; blue/navy/red/gold, existing typography and shell; preserve mobile drawer and responsiveness. Not rendered screenshots.

### QB-P-01 — Question bank list

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Faceted bank list + version detail
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Curriculum, class, subject, chapter/topic, type, status, difficulty, tag. **Actions:** Search, view, create. **Primary work area:** Scoped rows and approval/usage counts.

**Field candidates:** QB-001, QB-002, QB-003, QB-CTX-001, QB-CTX-002, QB-CTX-003, QB-CTX-004. **Outputs:** QB-OUT-001, QB-OUT-002.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### QB-P-02 — Question editor

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Question content editor + academic cascade
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Draft/version, question type, parent hierarchy. **Actions:** Edit content, metadata, answer structure. **Primary work area:** Question revision and validation.

**Field candidates:** QB-004, QB-005, QB-006, QB-007, QB-009, QB-010, QB-026, QB-027, QB-028, QB-029, QB-IN-031, QB-IN-032, QB-CTX-001, QB-CTX-002, QB-CTX-003, QB-CTX-004. **Outputs:** QB-OUT-003, QB-OUT-004, QB-OUT-005, QB-OUT-006, QB-OUT-007.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### QB-P-03 — Question components and media

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Typed options/subparts/media editor
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Version, component kind, media state. **Actions:** Options, subparts, stimulus, equation/graph, attachment. **Primary work area:** Structured content and safe preview.

**Field candidates:** QB-008, QB-011, QB-012, QB-013, QB-014, QB-015, QB-016, QB-017, QB-018, QB-019, QB-020, QB-021, QB-022, QB-023, QB-024, QB-025, QB-IN-033, QB-CTX-001, QB-CTX-002, QB-CTX-003, QB-CTX-004. **Outputs:** QB-OUT-008, QB-OUT-009, QB-OUT-010, QB-OUT-011, QB-OUT-012, QB-OUT-013, QB-OUT-014, QB-OUT-015.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### QB-P-04 — Validation and preview

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Question vs answer tabs + validation
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Version, type, scope. **Actions:** Check marks, duplicate hint, preview. **Primary work area:** Errors, answer/marking scheme preview.

**Field candidates:** QB-IN-034, QB-CTX-001, QB-CTX-002, QB-CTX-003, QB-CTX-004. **Outputs:** QB-OUT-016, QB-OUT-017, QB-OUT-018.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### QB-P-05 — Review queue

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Review queue + immutable revision diff
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Status, reviewer scope, author. **Actions:** Submit, return, approve. **Primary work area:** Review evidence and immutable version.

**Field candidates:** QB-030, QB-IN-035, QB-CTX-001, QB-CTX-002, QB-CTX-003, QB-CTX-004. **Outputs:** QB-OUT-019, QB-OUT-020, QB-OUT-021.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### QB-P-06 — Question history and usage

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Version history + permitted paper usage
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Question ID/version, exam/paper usage scope. **Actions:** Inspect, create revision, archive. **Primary work area:** Version lineage and authorized usage.

**Field candidates:** QB-IN-036, QB-CTX-001, QB-CTX-002, QB-CTX-003, QB-CTX-004. **Outputs:** QB-OUT-022, QB-OUT-023, QB-OUT-024.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### QB-P-07 — Types, tags and sources

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Type policy and tags registry
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Type, tag, status, source. **Actions:** Configure authorized classification. **Primary work area:** Type policy and metadata.

**Field candidates:** QB-IN-037, QB-CTX-001, QB-CTX-002, QB-CTX-003, QB-CTX-004. **Outputs:** QB-OUT-025, QB-OUT-026.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### QB-P-08 — Reports and restricted export

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Coverage/contribution tables + private export
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Scope, status, author, type, date. **Actions:** Report, preview, export. **Primary work area:** Authorized contribution and bank analytics.

**Field candidates:** QB-IN-038, QB-CTX-001, QB-CTX-002, QB-CTX-003, QB-CTX-004. **Outputs:** QB-OUT-027, QB-OUT-028, QB-OUT-029.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

## Proposed dialog register
| Dialog ID | Function | Page | Purpose | Exact input context | Confirmation guard |
| --- | --- | --- | --- | --- | --- |
| QB-DLG-001 | QB-F-003 | QB-P-02 | Create question identity/draft | academic hierarchy; question type; fields: QB-001, QB-002, QB-003, QB-004, QB-005, QB-006, QB-IN-031, QB-IN-032 | M13 approved hierarchy and M12 exact applicability |
| QB-DLG-002 | QB-F-017 | QB-P-04 | Preview question and answer | version; authorized view type; fields: QB-IN-036, QB-IN-034 | Answer permission separate; no draft public access |
| QB-DLG-003 | QB-F-019 | QB-P-05 | Submit for review | draft revision; validation fingerprint; fields: QB-IN-036, QB-030 | Exact content/media fingerprint; assigned reviewer scope |
| QB-DLG-004 | QB-F-020 | QB-P-05 | Return with comment | review; reason; revision; fields: QB-IN-036, QB-030, QB-IN-035 | Append-only reviewer evidence |
| QB-DLG-005 | QB-F-022 | QB-P-06 | Create revision of approved question | approved source version; fields: QB-IN-036, QB-IN-032 | Old version and usages remain intact |
| QB-DLG-006 | QB-F-023 | QB-P-06 | Archive for new use | question/version; reason; revision; fields: QB-IN-036 | No new selection; old pinned paper history kept |
| QB-DLG-007 | QB-F-029 | QB-P-08 | Restricted export | exact version selection; purpose; format; fields: QB-IN-036, QB-IN-038 | Export authorization; answers separate; no student access |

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

