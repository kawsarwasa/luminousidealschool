> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M21-09 — Automatic Result Processing: UI UX Wireframe

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Design baseline
Original dashboard shell/logo/CSS authoritative, no new palette. Portal responsive navigation only for granted routes. Keyboard labels, focus restoration, table captions, narrow screen scrolling, explicit errors and retry, no meaning by color alone.

### RP-P-01 — Result preparation

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / class / marks approval revision
├ Source revision + status + scoped list
├ Workspace: RP-F-001, RP-F-002, RP-F-003, RP-F-004
├ Inputs: RP-IN-001, RP-IN-002, RP-IN-003, RP-IN-004, RP-IN-005, RP-IN-006
└ Output: RP-OUT-001 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Batch readiness, source hash, rule versions, candidate count and blockers.

### RP-P-02 — Calculation workspace

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / class / batch
├ Source revision + status + scoped list
├ Workspace: RP-F-005, RP-F-006, RP-F-007, RP-F-008, RP-F-009, RP-F-010, RP-F-011
├ Inputs: RP-IN-007, RP-IN-008, RP-IN-009, RP-IN-010, RP-IN-011, RP-IN-012
└ Output: RP-OUT-002 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Subject total/percentage/grade/GP/pass, component status, overall total/GPA/status, exceptions.

### RP-P-03 — Tabulation and analytics

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / class / subject / batch
├ Source revision + status + scoped list
├ Workspace: RP-F-012, RP-F-013, RP-F-014, RP-F-015, RP-F-016
├ Inputs: RP-IN-013, RP-IN-014, RP-IN-015, RP-IN-016, RP-IN-017, RP-IN-018
└ Output: RP-OUT-003 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Individual/tabulation, subject distributions, evaluated/excluded counts, optional merit, scoped PDF/XLSX.

### RP-P-04 — Review and publication

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / class / status
├ Source revision + status + scoped list
├ Workspace: RP-F-017, RP-F-018, RP-F-019, RP-F-020
├ Inputs: RP-IN-019, RP-IN-020, RP-IN-021, RP-IN-022, RP-IN-023
└ Output: RP-OUT-004 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Review decision, publish status, current version and source hash.

### RP-P-05 — Result revisions

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / class / candidate / revision
├ Source revision + status + scoped list
├ Workspace: RP-F-021, RP-F-022, RP-F-023, RP-F-024, RP-F-025
├ Inputs: RP-IN-024, RP-IN-025, RP-IN-026, RP-IN-027, RP-IN-028
└ Output: RP-OUT-005 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Prior/new result linkage, revision reason, affected document/promotion references.

## Dialogs
| ID | Page | Function | Purpose | Candidate fields | Behavior |
| --- | --- | --- | --- | --- | --- |
| RP-DLG-001 | RP-P-02 | RP-F-007 | Apply optional subject policy | RP-IN-007, RP-IN-008, RP-IN-009, RP-IN-010, RP-IN-011, RP-IN-012 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-002 | RP-P-02 | RP-F-008 | Apply weighted assessment | RP-IN-007, RP-IN-008, RP-IN-009, RP-IN-010, RP-IN-011, RP-IN-012 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-003 | RP-P-03 | RP-F-016 | Export tabulation | RP-IN-013, RP-IN-014, RP-IN-015, RP-IN-016, RP-IN-017, RP-IN-018 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-004 | RP-P-04 | RP-F-017 | Submit result batch | RP-IN-019, RP-IN-020, RP-IN-021, RP-IN-022, RP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-005 | RP-P-04 | RP-F-018 | Approve or reject | RP-IN-019, RP-IN-020, RP-IN-021, RP-IN-022, RP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-006 | RP-P-04 | RP-F-019 | Publish approved result | RP-IN-019, RP-IN-020, RP-IN-021, RP-IN-022, RP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-007 | RP-P-05 | RP-F-022 | Request result correction | RP-IN-024, RP-IN-025, RP-IN-026, RP-IN-027, RP-IN-028 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-008 | RP-P-05 | RP-F-023 | Reprocess new revision | RP-IN-024, RP-IN-025, RP-IN-026, RP-IN-027, RP-IN-028 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| RP-DLG-009 | RP-P-05 | RP-F-024 | Supersede after approval | RP-IN-024, RP-IN-025, RP-IN-026, RP-IN-027, RP-IN-028 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

## Common states
Loading, empty, invalid, denied, unavailable, stale/conflict, pending review, success, artifact not ready, failed and retry. No success before confirmed service result.

## R2 critical action placement and guard states

RP-F-004 shows required missing count before process; RP-F-018 reviewer sees source and result fingerprint; RP-F-019 confirm exact batch and current publication impact; RP-F-024 prior/new version comparison. Rank disabled when missing policy.

Use existing shell, typography, logo, CSS and responsive rules. Form controls are action-specific per Step 04 R2 matrix. Show only authorized actions; server independently denies unauthorized requests. Pending/invalid/stale/denied/empty/ready are distinct states; retain safe form values after validation failure, never echo secrets. Confirm mutation with exact selected revision and receipt; no success before commit. Dialog focus returns to triggering control; errors announced and keyboard accessible.
