> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M25-09 — Student Portal: UI UX Wireframe

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Design baseline
Original dashboard shell/logo/CSS authoritative, no new palette. Portal responsive navigation only for granted routes. Keyboard labels, focus restoration, table captions, narrow screen scrolling, explicit errors and retry, no meaning by color alone.

### STP-P-01 — Student dashboard and profile

```text
Original shell / breadcrumb / authorized page title
┌ Context: own identity / authorized academic year
├ Source revision + status + scoped list
├ Workspace: STP-F-001, STP-F-002, STP-F-003, STP-F-004
├ Inputs: STP-IN-001, STP-IN-002, STP-IN-003, STP-IN-004
└ Output: STP-OUT-001 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Own profile, class/roll/subjects and academic history.

### STP-P-02 — Learning information

```text
Original shell / breadcrumb / authorized page title
┌ Context: own enrollment / year / date
├ Source revision + status + scoped list
├ Workspace: STP-F-005, STP-F-006, STP-F-007
├ Inputs: STP-IN-005, STP-IN-006, STP-IN-007, STP-IN-008
└ Output: STP-OUT-002 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Own published routine, syllabus and relevant notices.

### STP-P-03 — Examination

```text
Original shell / breadcrumb / authorized page title
┌ Context: own enrollment / exam
├ Source revision + status + scoped list
├ Workspace: STP-F-008, STP-F-009, STP-F-010
├ Inputs: STP-IN-009, STP-IN-010, STP-IN-011, STP-IN-012
└ Output: STP-OUT-003 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Own published exam schedule/roll, admit card status/download, published seat.

### STP-P-04 — Results

```text
Original shell / breadcrumb / authorized page title
┌ Context: own enrollment / exam / published version
├ Source revision + status + scoped list
├ Workspace: STP-F-011, STP-F-012, STP-F-013
├ Inputs: STP-IN-013, STP-IN-014, STP-IN-015, STP-IN-016
└ Output: STP-OUT-004 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Own published result, allowed history, marksheet status/download.

### STP-P-05 — Account preferences

```text
Original shell / breadcrumb / authorized page title
┌ Context: own account / language
├ Source revision + status + scoped list
├ Workspace: STP-F-014, STP-F-015, STP-F-016
├ Inputs: STP-IN-017, STP-IN-018, STP-IN-019, STP-IN-020, STP-IN-021, STP-IN-022
└ Output: STP-OUT-005 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Password change outcome and language preference; no password echoed.

## Dialogs
| ID | Page | Function | Purpose | Candidate fields | Behavior |
| --- | --- | --- | --- | --- | --- |
| STP-DLG-001 | STP-P-03 | STP-F-009 | Download admit card | STP-IN-009, STP-IN-010, STP-IN-011, STP-IN-012 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| STP-DLG-002 | STP-P-04 | STP-F-012 | Download marksheet | STP-IN-013, STP-IN-014, STP-IN-015, STP-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| STP-DLG-003 | STP-P-05 | STP-F-014 | Change password | STP-IN-017, STP-IN-018, STP-IN-019, STP-IN-020, STP-IN-021, STP-IN-022 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| STP-DLG-004 | STP-P-05 | STP-F-015 | Change language | STP-IN-017, STP-IN-018, STP-IN-019, STP-IN-020, STP-IN-021, STP-IN-022 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

## Common states
Loading, empty, invalid, denied, unavailable, stale/conflict, pending review, success, artifact not ready, failed and retry. No success before confirmed service result.

## R2 critical action placement and guard states

STP-F-009 and 012 disabled until authorized ready artifact; denial never leaks other student existence. STP-F-013 clearly historical; no arbitrary student selector; session expiry returns to M05 login.

Use existing shell, typography, logo, CSS and responsive rules. Form controls are action-specific per Step 04 R2 matrix. Show only authorized actions; server independently denies unauthorized requests. Pending/invalid/stale/denied/empty/ready are distinct states; retain safe form values after validation failure, never echo secrets. Confirm mutation with exact selected revision and receipt; no success before commit. Dialog focus returns to triggering control; errors announced and keyboard accessible.
