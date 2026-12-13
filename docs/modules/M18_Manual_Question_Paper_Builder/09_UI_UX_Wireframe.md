# M18-09 — UI UX Wireframe | Manual Question Paper Builder

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Page wireframes (textual design)
Original dashboard/public HTML/CSS cascade and SVG logo remain authoritative; blue/navy/red/gold, existing typography and shell; preserve mobile drawer and responsiveness. Not rendered screenshots.

### MP-P-01 — Paper workspace

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Paper version register + create dialog
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Exam subject, state, set, version. **Actions:** Create, clone, inspect history. **Primary work area:** Paper register and dependency readiness.

**Field candidates:** MP-IN-001, MP-IN-002, MP-IN-003, MP-CTX-001, MP-CTX-002, MP-CTX-003, MP-CTX-004. **Outputs:** MP-OUT-001, MP-OUT-002, MP-OUT-003.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### MP-P-02 — Paper context and sections

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Header and ordered section forms
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Paper, subject, language, template. **Actions:** Set duration, instructions, section counts. **Primary work area:** Draft context and section blueprint.

**Field candidates:** MP-IN-004, MP-IN-005, MP-IN-006, MP-IN-007, MP-IN-008, MP-IN-009, MP-IN-010, MP-IN-011, MP-IN-012, MP-IN-013, MP-IN-014, MP-CTX-001, MP-CTX-002, MP-CTX-003, MP-CTX-004. **Outputs:** MP-OUT-004, MP-OUT-005, MP-OUT-006, MP-OUT-007.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### MP-P-03 — Question selection and ordering

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Eligible question bank + ordered selection list
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Section, approved bank filters. **Actions:** Select, replace, reorder, remove. **Primary work area:** Pinned questions and ordering.

**Field candidates:** MP-IN-015, MP-IN-016, MP-IN-017, MP-IN-018, MP-IN-019, MP-CTX-001, MP-CTX-002, MP-CTX-003, MP-CTX-004. **Outputs:** MP-OUT-008, MP-OUT-009, MP-OUT-010, MP-OUT-011, MP-OUT-012.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### MP-P-04 — Validation and preview

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Printed/answerable totals + question/key preview tabs
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Paper version, section, issue severity. **Actions:** Validate, inspect question/answer preview. **Primary work area:** Marks, numbering, answer/marking consistency.

**Field candidates:** MP-IN-020, MP-CTX-001, MP-CTX-002, MP-CTX-003, MP-CTX-004. **Outputs:** MP-OUT-013, MP-OUT-014, MP-OUT-015, MP-OUT-016.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### MP-P-05 — Paper review

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Review fingerprint and decision
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** State, assigned reviewer, paper revision. **Actions:** Submit, return, approve. **Primary work area:** Review record and approved snapshot.

**Field candidates:** MP-IN-021, MP-CTX-001, MP-CTX-002, MP-CTX-003, MP-CTX-004. **Outputs:** MP-OUT-017, MP-OUT-018.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### MP-P-06 — Artifact rendering and export

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Artifact status + separate key controls
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Approved version, artifact type. **Actions:** Render, download, print. **Primary work area:** Private PDF/DOCX/answer key.

**Field candidates:** MP-IN-022, MP-IN-023, MP-CTX-001, MP-CTX-002, MP-CTX-003, MP-CTX-004. **Outputs:** MP-OUT-019, MP-OUT-020, MP-OUT-021, MP-OUT-022.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### MP-P-07 — Paper history and usage

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Historical snapshot + usage/correction dialog
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Paper series, version, exam/set, scope. **Actions:** Read history, create revision. **Primary work area:** Immutable issued content and usage summary.

**Field candidates:** MP-IN-024, MP-CTX-001, MP-CTX-002, MP-CTX-003, MP-CTX-004. **Outputs:** MP-OUT-023, MP-OUT-024, MP-OUT-025.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

## Proposed dialog register
| Dialog ID | Function | Page | Purpose | Exact input context | Confirmation guard |
| --- | --- | --- | --- | --- | --- |
| MP-DLG-001 | MP-F-002 | MP-P-01 | Create paper draft | exact M20 exam subject; set; title; fields: MP-IN-001, MP-IN-002, MP-IN-004 | Real authorized editable exam context required; no fabricated exam |
| MP-DLG-002 | MP-F-003 | MP-P-01 | Clone paper version | source version; target context; fields: MP-IN-003, MP-IN-001, MP-IN-002 | Revalidate all pinned questions and target context |
| MP-DLG-003 | MP-F-010 | MP-P-03 | Replace selected question | paper question; new version; revision; fields: MP-IN-003, MP-IN-015, MP-IN-016 | Approved compatible version, revalidate marks |
| MP-DLG-004 | MP-F-012 | MP-P-03 | Remove draft selection | row; revision; fields: MP-IN-003, MP-IN-016 | Only editable draft; no approved mutation |
| MP-DLG-005 | MP-F-015 | MP-P-04 | Preview numbering and paper | draft or approved version; view mode; fields: MP-IN-003, MP-IN-017, MP-IN-020 | No answer leakage; section numbering deterministic |
| MP-DLG-006 | MP-F-016 | MP-P-04 | Preview answer key/marking scheme | version; answer permission; fields: MP-IN-003, MP-IN-019, MP-IN-020 | Exact question version and option display mapping |
| MP-DLG-007 | MP-F-017 | MP-P-05 | Submit paper for review | draft revision; validation fingerprint; fields: MP-IN-003 | All hard checks pass; bind exact content/option order |
| MP-DLG-008 | MP-F-018 | MP-P-05 | Return or approve paper | review; decision; reason; fields: MP-IN-003, MP-IN-021 | No default self approval; exact approved snapshot |
| MP-DLG-009 | MP-F-021 | MP-P-06 | Export key and scheme | approved version; answer permission; fields: MP-IN-003, MP-IN-022 | Separate permission and artifact type |
| MP-DLG-010 | MP-F-022 | MP-P-06 | Print/download paper | artifact ID; authority; fields: MP-IN-023 | Current authorization each request; no public raw URL |
| MP-DLG-011 | MP-F-024 | MP-P-07 | Create correction revision | approved source; reason; fields: MP-IN-003, MP-IN-024 | No overwrite; M20 correction gate if issued |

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

