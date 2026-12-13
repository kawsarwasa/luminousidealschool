> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M24-09 — Automatic Seat Plan: UI UX Wireframe

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Design baseline
Original dashboard shell/logo/CSS authoritative, no new palette. Portal responsive navigation only for granted routes. Keyboard labels, focus restoration, table captions, narrow screen scrolling, explicit errors and retry, no meaning by color alone.

### SP-P-01 — Room layout

```text
Original shell / breadcrumb / authorized page title
┌ Context: room / layout status / version
├ Source revision + status + scoped list
├ Workspace: SP-F-001, SP-F-002, SP-F-003
├ Inputs: SP-IN-001, SP-IN-002, SP-IN-003, SP-IN-004, SP-IN-005, SP-IN-006, SP-IN-007
└ Output: SP-OUT-001 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Approved layout version, seat labels and availability, room capacity.

### SP-P-02 — Seat plan setup

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / exact session / class / room
├ Source revision + status + scoped list
├ Workspace: SP-F-004, SP-F-005, SP-F-006, SP-F-007, SP-F-008
├ Inputs: SP-IN-008, SP-IN-009, SP-IN-010, SP-IN-011, SP-IN-012, SP-IN-013, SP-IN-014, SP-IN-015, SP-IN-016
└ Output: SP-OUT-002 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Session candidate count, effective room seats, shortage, approved mixing/lock policy.

### SP-P-03 — Generation and adjustment

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / session / plan / job status
├ Source revision + status + scoped list
├ Workspace: SP-F-009, SP-F-010, SP-F-011, SP-F-012, SP-F-013, SP-F-014
├ Inputs: SP-IN-017, SP-IN-018, SP-IN-019, SP-IN-020, SP-IN-021, SP-IN-022, SP-IN-023
└ Output: SP-OUT-003 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Grid candidate/seat, unassigned list, utilization, job outcome, conflicts.

### SP-P-04 — Approval and publication

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / session / plan status
├ Source revision + status + scoped list
├ Workspace: SP-F-015, SP-F-016, SP-F-017, SP-F-018
├ Inputs: SP-IN-024, SP-IN-025, SP-IN-026, SP-IN-027, SP-IN-028
└ Output: SP-OUT-004 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Plan approval/publication status, current revision, change impact.

### SP-P-05 — Reports

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / session / room / class
├ Source revision + status + scoped list
├ Workspace: SP-F-019, SP-F-020, SP-F-021, SP-F-022, SP-F-023
├ Inputs: SP-IN-029, SP-IN-030, SP-IN-031, SP-IN-032, SP-IN-033
└ Output: SP-OUT-005 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Room grid, own seat, door sheet, bench slip, invigilator sheet, scoped PDF/print.

## Dialogs
| ID | Page | Function | Purpose | Candidate fields | Behavior |
| --- | --- | --- | --- | --- | --- |
| SP-DLG-001 | SP-P-01 | SP-F-001 | Create room layout version | SP-IN-001, SP-IN-002, SP-IN-003, SP-IN-004, SP-IN-005, SP-IN-006, SP-IN-007 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-002 | SP-P-01 | SP-F-002 | Mark unavailable seats | SP-IN-001, SP-IN-002, SP-IN-003, SP-IN-004, SP-IN-005, SP-IN-006, SP-IN-007 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-003 | SP-P-01 | SP-F-003 | Review layout | SP-IN-001, SP-IN-002, SP-IN-003, SP-IN-004, SP-IN-005, SP-IN-006, SP-IN-007 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-004 | SP-P-02 | SP-F-006 | Configure mixing and allocation order | SP-IN-008, SP-IN-009, SP-IN-010, SP-IN-011, SP-IN-012, SP-IN-013, SP-IN-014, SP-IN-015, SP-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-005 | SP-P-02 | SP-F-007 | Record special seats | SP-IN-008, SP-IN-009, SP-IN-010, SP-IN-011, SP-IN-012, SP-IN-013, SP-IN-014, SP-IN-015, SP-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-006 | SP-P-03 | SP-F-009 | Generate seat proposal | SP-IN-017, SP-IN-018, SP-IN-019, SP-IN-020, SP-IN-021, SP-IN-022, SP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-007 | SP-P-03 | SP-F-011 | Lock existing seats | SP-IN-017, SP-IN-018, SP-IN-019, SP-IN-020, SP-IN-021, SP-IN-022, SP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-008 | SP-P-03 | SP-F-012 | Rearrange seats | SP-IN-017, SP-IN-018, SP-IN-019, SP-IN-020, SP-IN-021, SP-IN-022, SP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-009 | SP-P-03 | SP-F-013 | Regenerate | SP-IN-017, SP-IN-018, SP-IN-019, SP-IN-020, SP-IN-021, SP-IN-022, SP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-010 | SP-P-04 | SP-F-015 | Submit plan | SP-IN-024, SP-IN-025, SP-IN-026, SP-IN-027, SP-IN-028 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-011 | SP-P-04 | SP-F-016 | Approve or reject plan | SP-IN-024, SP-IN-025, SP-IN-026, SP-IN-027, SP-IN-028 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-012 | SP-P-04 | SP-F-017 | Publish plan | SP-IN-024, SP-IN-025, SP-IN-026, SP-IN-027, SP-IN-028 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-013 | SP-P-04 | SP-F-018 | Revise published plan | SP-IN-024, SP-IN-025, SP-IN-026, SP-IN-027, SP-IN-028 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-014 | SP-P-05 | SP-F-021 | Produce door and bench sheets | SP-IN-029, SP-IN-030, SP-IN-031, SP-IN-032, SP-IN-033 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-015 | SP-P-05 | SP-F-022 | Produce invigilator list | SP-IN-029, SP-IN-030, SP-IN-031, SP-IN-032, SP-IN-033 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| SP-DLG-016 | SP-P-05 | SP-F-023 | Export and print | SP-IN-029, SP-IN-030, SP-IN-031, SP-IN-032, SP-IN-033 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

## Common states
Loading, empty, invalid, denied, unavailable, stale/conflict, pending review, success, artifact not ready, failed and retry. No success before confirmed service result.

## R2 critical action placement and guard states

SP-F-008 show capacity vs eligible count and missing data; SP-F-012 move dialog validates target seat/lock; SP-F-013 regeneration preview locked/unlocked counts; SP-F-017 confirm exact plan; student sees only own room/seat.

Use existing shell, typography, logo, CSS and responsive rules. Form controls are action-specific per Step 04 R2 matrix. Show only authorized actions; server independently denies unauthorized requests. Pending/invalid/stale/denied/empty/ready are distinct states; retain safe form values after validation failure, never echo secrets. Confirm mutation with exact selected revision and receipt; no success before commit. Dialog focus returns to triggering control; errors announced and keyboard accessible.
