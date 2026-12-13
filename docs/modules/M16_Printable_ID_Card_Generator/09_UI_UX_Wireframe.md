# M16-09 — UI UX Wireframe | Printable ID Card Generator

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Page wireframes (textual design)
Original dashboard/public HTML/CSS cascade and SVG logo remain authoritative; blue/navy/red/gold, existing typography and shell; preserve mobile drawer and responsiveness. Not rendered screenshots.

### ID-P-01 — ID card templates

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Template version cards/table
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Holder type, state, version. **Actions:** Create, edit, clone, archive. **Primary work area:** Template registry, version.

**Field candidates:** ID-IN-001, ID-IN-002, ID-IN-003, ID-CTX-001, ID-CTX-002, ID-CTX-003, ID-CTX-004. **Outputs:** ID-OUT-001, ID-OUT-002, ID-OUT-003, ID-OUT-004.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### ID-P-02 — Template editor and preview

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Physical mm canvas + safe placeholder list + accessible form
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Draft template, holder type, layout. **Actions:** Configure allowed placeholders and print layout. **Primary work area:** Preview using safe sample or scoped holder.

**Field candidates:** ID-IN-004, ID-IN-005, ID-IN-006, ID-IN-007, ID-IN-008, ID-CTX-001, ID-CTX-002, ID-CTX-003, ID-CTX-004. **Outputs:** ID-OUT-005, ID-OUT-006, ID-OUT-007, ID-OUT-008.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### ID-P-03 — Template review

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Layout preview + reviewer decision
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Template version, state, revision. **Actions:** Submit, return, approve. **Primary work area:** Approval and immutable version.

**Field candidates:** ID-IN-009, ID-CTX-001, ID-CTX-002, ID-CTX-003, ID-CTX-004. **Outputs:** ID-OUT-009, ID-OUT-010.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### ID-P-04 — Holder selection and readiness

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Scoped holder results + readiness panel
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Holder type, year/class or staff scope, eligibility. **Actions:** Search, select, verify. **Primary work area:** Authorized holder selection, missing fields.

**Field candidates:** ID-IN-010, ID-IN-011, ID-IN-012, ID-IN-013, ID-CTX-001, ID-CTX-002, ID-CTX-003, ID-CTX-004. **Outputs:** ID-OUT-011, ID-OUT-012, ID-OUT-013.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### ID-P-05 — Individual issuance

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Card preview + issue/print confirmation
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Holder, approved template, issue/expiry date. **Actions:** Preview, issue, print. **Primary work area:** Immutable issued snapshot and PDF.

**Field candidates:** ID-IN-014, ID-IN-015, ID-IN-016, ID-IN-017, ID-IN-018, ID-IN-019, ID-CTX-001, ID-CTX-002, ID-CTX-003, ID-CTX-004. **Outputs:** ID-OUT-014, ID-OUT-015, ID-OUT-016, ID-OUT-017.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### ID-P-06 — Bulk issuance

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Bulk preview table + atomic confirmation + outcomes
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Approved template, selected holders, dates. **Actions:** Preview, confirm, inspect results. **Primary work area:** Eligible set and per-holder outcome.

**Field candidates:** ID-IN-020, ID-IN-021, ID-CTX-001, ID-CTX-002, ID-CTX-003, ID-CTX-004. **Outputs:** ID-OUT-018, ID-OUT-019, ID-OUT-020.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

### ID-P-07 — Issued card history

```text
┌────────────────────────────────────────┐
│ Existing topbar / breadcrumb / context │
├────────────────────────────────────────┤
│ Scoped filters + authorized actions    │
│ Issued history table + reprint/replacement drawer
│ Validation / status / audit / paging    │
└────────────────────────────────────────┘
```

**Filters:** Holder, document no, issue status/date. **Actions:** Read, reprint, controlled replacement. **Primary work area:** Original snapshot and artifact/history.

**Field candidates:** ID-IN-022, ID-IN-023, ID-CTX-001, ID-CTX-002, ID-CTX-003, ID-CTX-004. **Outputs:** ID-OUT-021, ID-OUT-022, ID-OUT-023.

Mobile: single column, horizontal scroll only for data grid, labeled row actions and keyboard-accessible alternative. Loading skeleton; empty only after successful query; errors preserve safe draft; conflicts reload exact revision; forbidden hides unauthorized action and returns server denial.

## Proposed dialog register
| Dialog ID | Function | Page | Purpose | Exact input context | Confirmation guard |
| --- | --- | --- | --- | --- | --- |
| ID-DLG-001 | ID-F-002 | ID-P-01 | Create template draft | name; holder type; proposed layout; fields: ID-IN-001, ID-IN-002, ID-IN-004, ID-IN-005, ID-IN-006 | Allowed types student/staff; no device fields |
| ID-DLG-002 | ID-F-003 | ID-P-01 | Clone template version | source template; new version; fields: ID-IN-003 | Approved layout immutable |
| ID-DLG-003 | ID-F-004 | ID-P-01 | Archive template | template; reason; revision; fields: ID-IN-003 | No new use, existing issued records retained |
| ID-DLG-004 | ID-F-007 | ID-P-02 | Preview safe sample | draft template; synthetic sample; fields: ID-IN-003, ID-IN-008 | No real PII in sample defaults |
| ID-DLG-005 | ID-F-008 | ID-P-02 | Preview authorized holder | template; holder ref; permission scope; fields: ID-IN-003, ID-IN-008, ID-IN-010, ID-IN-011 | Minimum approved fields only; no NID/salary/guardian secrets |
| ID-DLG-006 | ID-F-009 | ID-P-03 | Submit template review | template revision and layout fingerprint; fields: ID-IN-003, ID-IN-004, ID-IN-005, ID-IN-006 | Validate layout schema and print bounds; no auto approval |
| ID-DLG-007 | ID-F-010 | ID-P-03 | Review template | revision; decision; reason; fields: ID-IN-003, ID-IN-009 | M05 authorized reviewer; exact immutable approved version |
| ID-DLG-008 | ID-F-014 | ID-P-05 | Preview individual card | holder; template; issue/expiry; fields: ID-IN-010, ID-IN-011, ID-IN-014, ID-IN-015, ID-IN-016 | Current fields resolved from sources; no document number allocation on preview |
| ID-DLG-009 | ID-F-015 | ID-P-05 | Issue individual card | holder; approved template; dates; operation ID; fields: ID-IN-010, ID-IN-011, ID-IN-014, ID-IN-015, ID-IN-016, ID-IN-017, ID-IN-018 | Unique document no; dates valid; atomic idempotency |
| ID-DLG-010 | ID-F-017 | ID-P-05 | Download/print card | issued ID; authorization; fields: ID-IN-022, ID-IN-019 | Scope enforced at each access; no public raw file URL |
| ID-DLG-011 | ID-F-018 | ID-P-06 | Preview bulk selection | template; holder IDs; dates; fields: ID-IN-014, ID-IN-015, ID-IN-016, ID-IN-020 | Exact selection + revision fingerprint; no silent skip |
| ID-DLG-012 | ID-F-019 | ID-P-06 | Confirm bulk issue | preview fingerprint; operation ID; fields: ID-IN-014, ID-IN-015, ID-IN-016, ID-IN-020, ID-IN-021 | Recheck all holders; atomicity/partial policy to approve before implementation |
| ID-DLG-013 | ID-F-023 | ID-P-07 | Controlled replacement | original card; reason; approved template; dates; fields: ID-IN-022, ID-IN-023, ID-IN-014, ID-IN-015, ID-IN-016 | Original immutable; exact replacement state policy pending |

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

