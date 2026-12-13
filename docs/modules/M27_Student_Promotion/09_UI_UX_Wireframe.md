> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M27-09 — Student Promotion: UI UX Wireframe

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Design baseline
Original dashboard shell/logo/CSS authoritative, no new palette. Portal responsive navigation only for granted routes. Keyboard labels, focus restoration, table captions, narrow screen scrolling, explicit errors and retry, no meaning by color alone.

### PR-P-01 — Promotion setup

```text
Original shell / breadcrumb / authorized page title
┌ Context: source year / target year / source class / batch status
├ Source revision + status + scoped list
├ Workspace: PR-F-001, PR-F-002, PR-F-003, PR-F-004
├ Inputs: PR-IN-001, PR-IN-002, PR-IN-003, PR-IN-004, PR-IN-005, PR-IN-006, PR-IN-007, PR-IN-008, PR-IN-009
└ Output: PR-OUT-001 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Source/target year and mapping, published result reference, deterministic roll rule.

### PR-P-02 — Candidate review

```text
Original shell / breadcrumb / authorized page title
┌ Context: source year / source class / decision type
├ Source revision + status + scoped list
├ Workspace: PR-F-005, PR-F-006, PR-F-007, PR-F-008, PR-F-009
├ Inputs: PR-IN-010, PR-IN-011, PR-IN-012, PR-IN-013, PR-IN-014, PR-IN-015
└ Output: PR-OUT-002 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Candidate recommendation, promote/repeat/graduate/exception, override reason.

### PR-P-03 — Placement preview

```text
Original shell / breadcrumb / authorized page title
┌ Context: target year / class / section / shift / group
├ Source revision + status + scoped list
├ Workspace: PR-F-010, PR-F-011, PR-F-012, PR-F-013
├ Inputs: PR-IN-016, PR-IN-017, PR-IN-018, PR-IN-019, PR-IN-020
└ Output: PR-OUT-003 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Target placement/subjects, projected capacity, new roll preview and conflicts.

### PR-P-04 — Approval and execution

```text
Original shell / breadcrumb / authorized page title
┌ Context: source/target year / batch / status
├ Source revision + status + scoped list
├ Workspace: PR-F-014, PR-F-015, PR-F-016, PR-F-017, PR-F-018
├ Inputs: PR-IN-021, PR-IN-022, PR-IN-023, PR-IN-024, PR-IN-025
└ Output: PR-OUT-004 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Approval and execution receipt, per-selected outcome, explicit rollback/failed status.

### PR-P-05 — History and correction

```text
Original shell / breadcrumb / authorized page title
┌ Context: source/target year / class / student / status
├ Source revision + status + scoped list
├ Workspace: PR-F-019, PR-F-020, PR-F-021, PR-F-022, PR-F-023
├ Inputs: PR-IN-026, PR-IN-027, PR-IN-028, PR-IN-029, PR-IN-030
└ Output: PR-OUT-005 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Historical old/new enrollment link, corrections, promoted/repeat/graduated and exception reports.

## Dialogs
| ID | Page | Function | Purpose | Candidate fields | Behavior |
| --- | --- | --- | --- | --- | --- |
| PR-DLG-001 | PR-P-01 | PR-F-001 | Create promotion batch | PR-IN-001, PR-IN-002, PR-IN-003, PR-IN-004, PR-IN-005, PR-IN-006, PR-IN-007, PR-IN-008, PR-IN-009 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-002 | PR-P-01 | PR-F-002 | Configure class mapping | PR-IN-001, PR-IN-002, PR-IN-003, PR-IN-004, PR-IN-005, PR-IN-006, PR-IN-007, PR-IN-008, PR-IN-009 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-003 | PR-P-01 | PR-F-003 | Configure roll rule | PR-IN-001, PR-IN-002, PR-IN-003, PR-IN-004, PR-IN-005, PR-IN-006, PR-IN-007, PR-IN-008, PR-IN-009 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-004 | PR-P-02 | PR-F-005 | Generate recommendation | PR-IN-010, PR-IN-011, PR-IN-012, PR-IN-013, PR-IN-014, PR-IN-015 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-005 | PR-P-02 | PR-F-007 | Set manual override | PR-IN-010, PR-IN-011, PR-IN-012, PR-IN-013, PR-IN-014, PR-IN-015 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-006 | PR-P-02 | PR-F-008 | Assign repeat or graduation | PR-IN-010, PR-IN-011, PR-IN-012, PR-IN-013, PR-IN-014, PR-IN-015 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-007 | PR-P-04 | PR-F-014 | Submit promotion plan | PR-IN-021, PR-IN-022, PR-IN-023, PR-IN-024, PR-IN-025 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-008 | PR-P-04 | PR-F-015 | Approve or reject | PR-IN-021, PR-IN-022, PR-IN-023, PR-IN-024, PR-IN-025 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-009 | PR-P-04 | PR-F-016 | Execute approved promotion | PR-IN-021, PR-IN-022, PR-IN-023, PR-IN-024, PR-IN-025 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-010 | PR-P-04 | PR-F-017 | Retry batch | PR-IN-021, PR-IN-022, PR-IN-023, PR-IN-024, PR-IN-025 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-011 | PR-P-05 | PR-F-020 | Request correction | PR-IN-026, PR-IN-027, PR-IN-028, PR-IN-029, PR-IN-030 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-012 | PR-P-05 | PR-F-021 | Apply authorized correction | PR-IN-026, PR-IN-027, PR-IN-028, PR-IN-029, PR-IN-030 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| PR-DLG-013 | PR-P-05 | PR-F-023 | Export report | PR-IN-026, PR-IN-027, PR-IN-028, PR-IN-029, PR-IN-030 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

## Common states
Loading, empty, invalid, denied, unavailable, stale/conflict, pending review, success, artifact not ready, failed and retry. No success before confirmed service result.

## R2 critical action placement and guard states

PR-F-013 preview occupancy/reservations/roll issues; PR-F-015 reviewer frozen plan; PR-F-016 explicit execute after approval and stale recheck; PR-F-021 correction before/after and downstream dependencies, no destructive rewrite.

Use existing shell, typography, logo, CSS and responsive rules. Form controls are action-specific per Step 04 R2 matrix. Show only authorized actions; server independently denies unauthorized requests. Pending/invalid/stale/denied/empty/ready are distinct states; retain safe form values after validation failure, never echo secrets. Confirm mutation with exact selected revision and receipt; no success before commit. Dialog focus returns to triggering control; errors announced and keyboard accessible.
