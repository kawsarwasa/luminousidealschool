> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M26-09 — Teacher Portal: UI UX Wireframe

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Design baseline
Original dashboard shell/logo/CSS authoritative, no new palette. Portal responsive navigation only for granted routes. Keyboard labels, focus restoration, table captions, narrow screen scrolling, explicit errors and retry, no meaning by color alone.

### TEP-P-01 — Teacher dashboard and profile

```text
Original shell / breadcrumb / authorized page title
┌ Context: own staff identity / authorized year
├ Source revision + status + scoped list
├ Workspace: TEP-F-001, TEP-F-002, TEP-F-003, TEP-F-004
├ Inputs: TEP-IN-001, TEP-IN-002, TEP-IN-003, TEP-IN-004
└ Output: TEP-OUT-001 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Own profile, assigned class/subject/student list within scope.

### TEP-P-02 — Routine and workload

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / date / assigned class/subject
├ Source revision + status + scoped list
├ Workspace: TEP-F-005, TEP-F-006, TEP-F-007
├ Inputs: TEP-IN-005, TEP-IN-006, TEP-IN-007
└ Output: TEP-OUT-002 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Own routine/workload and relevant notices.

### TEP-P-03 — Question and paper workspace

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / assigned class / subject / exam / status
├ Source revision + status + scoped list
├ Workspace: TEP-F-008, TEP-F-009, TEP-F-010, TEP-F-011, TEP-F-012
├ Inputs: TEP-IN-008, TEP-IN-009, TEP-IN-010, TEP-IN-011, TEP-IN-012, TEP-IN-013
└ Output: TEP-OUT-003 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Question contribution/status, authorized paper and generation outcome; key permission separate.

### TEP-P-04 — Examination workspace

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / class / subject / duty date
├ Source revision + status + scoped list
├ Workspace: TEP-F-013, TEP-F-014, TEP-F-015, TEP-F-016
├ Inputs: TEP-IN-014, TEP-IN-015, TEP-IN-016, TEP-IN-017, TEP-IN-018
└ Output: TEP-OUT-004 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Own exam duties, permitted marks grid/progress/results.

### TEP-P-05 — Leave and account

```text
Original shell / breadcrumb / authorized page title
┌ Context: own identity / leave year / status
├ Source revision + status + scoped list
├ Workspace: TEP-F-017, TEP-F-018, TEP-F-019, TEP-F-020, TEP-F-021
├ Inputs: TEP-IN-019, TEP-IN-020, TEP-IN-021, TEP-IN-022, TEP-IN-023
└ Output: TEP-OUT-005 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Own leave balance/status, submission outcome, preference/session outcome.

## Dialogs
| ID | Page | Function | Purpose | Candidate fields | Behavior |
| --- | --- | --- | --- | --- | --- |
| TEP-DLG-001 | TEP-P-03 | TEP-F-008 | Author question | TEP-IN-008, TEP-IN-009, TEP-IN-010, TEP-IN-011, TEP-IN-012, TEP-IN-013 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| TEP-DLG-002 | TEP-P-03 | TEP-F-010 | Build authorized paper | TEP-IN-008, TEP-IN-009, TEP-IN-010, TEP-IN-011, TEP-IN-012, TEP-IN-013 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| TEP-DLG-003 | TEP-P-03 | TEP-F-011 | Generate approved-bank paper proposal | TEP-IN-008, TEP-IN-009, TEP-IN-010, TEP-IN-011, TEP-IN-012, TEP-IN-013 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| TEP-DLG-004 | TEP-P-04 | TEP-F-014 | Enter permitted marks | TEP-IN-014, TEP-IN-015, TEP-IN-016, TEP-IN-017, TEP-IN-018 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| TEP-DLG-005 | TEP-P-05 | TEP-F-018 | Request leave | TEP-IN-019, TEP-IN-020, TEP-IN-021, TEP-IN-022, TEP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| TEP-DLG-006 | TEP-P-05 | TEP-F-020 | Change password or language | TEP-IN-019, TEP-IN-020, TEP-IN-021, TEP-IN-022, TEP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

## Common states
Loading, empty, invalid, denied, unavailable, stale/conflict, pending review, success, artifact not ready, failed and retry. No success before confirmed service result.

## R2 critical action placement and guard states

TEP-F-014 use M20 exact component form; disabled for unrelated assignment. TEP-F-012 separate permitted key action. TEP-F-018 owner leave form; balance/approval authoritative. Account controls M05.

Use existing shell, typography, logo, CSS and responsive rules. Form controls are action-specific per Step 04 R2 matrix. Show only authorized actions; server independently denies unauthorized requests. Pending/invalid/stale/denied/empty/ready are distinct states; retain safe form values after validation failure, never echo secrets. Confirm mutation with exact selected revision and receipt; no success before commit. Dialog focus returns to triggering control; errors announced and keyboard accessible.
