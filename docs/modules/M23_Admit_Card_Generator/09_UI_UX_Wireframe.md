> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M23-09 — Admit Card Generator: UI UX Wireframe

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Design baseline
Original dashboard shell/logo/CSS authoritative, no new palette. Portal responsive navigation only for granted routes. Keyboard labels, focus restoration, table captions, narrow screen scrolling, explicit errors and retry, no meaning by color alone.

### AD-P-01 — Candidate selection

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / class / section / eligibility
├ Source revision + status + scoped list
├ Workspace: AD-F-001, AD-F-002, AD-F-003
├ Inputs: AD-IN-001, AD-IN-002, AD-IN-003, AD-IN-004
└ Output: AD-OUT-001 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Eligible candidate list, exam/class/roll, schedule revision.

### AD-P-02 — Template and preview

```text
Original shell / breadcrumb / authorized page title
┌ Context: template version / language / issue date
├ Source revision + status + scoped list
├ Workspace: AD-F-004, AD-F-005, AD-F-006, AD-F-007, AD-F-008
├ Inputs: AD-IN-005, AD-IN-006, AD-IN-007, AD-IN-008, AD-IN-009, AD-IN-010, AD-IN-011
└ Output: AD-OUT-002 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: School/student/photo/roll, exam schedule/instructions, template/signature preview.

### AD-P-03 — Issue and print

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / class / batch
├ Source revision + status + scoped list
├ Workspace: AD-F-009, AD-F-010, AD-F-011, AD-F-012
├ Inputs: AD-IN-012, AD-IN-013, AD-IN-014, AD-IN-015, AD-IN-016
└ Output: AD-OUT-003 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Document number/date, PDF/print, render status/checksum.

### AD-P-04 — History and reissue

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / document number / status
├ Source revision + status + scoped list
├ Workspace: AD-F-013, AD-F-014, AD-F-015, AD-F-016, AD-F-017
├ Inputs: AD-IN-017, AD-IN-018, AD-IN-019, AD-IN-020, AD-IN-021
└ Output: AD-OUT-004 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Issue register, impacted schedule changes, supersession/revocation and own download.

## Dialogs
| ID | Page | Function | Purpose | Candidate fields | Behavior |
| --- | --- | --- | --- | --- | --- |
| AD-DLG-001 | AD-P-02 | AD-F-006 | Set instructions and schedule inclusion | AD-IN-005, AD-IN-006, AD-IN-007, AD-IN-008, AD-IN-009, AD-IN-010, AD-IN-011 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| AD-DLG-002 | AD-P-03 | AD-F-009 | Issue individual card | AD-IN-012, AD-IN-013, AD-IN-014, AD-IN-015, AD-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| AD-DLG-003 | AD-P-03 | AD-F-010 | Issue bulk cards | AD-IN-012, AD-IN-013, AD-IN-014, AD-IN-015, AD-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| AD-DLG-004 | AD-P-03 | AD-F-011 | Render and retry PDF | AD-IN-012, AD-IN-013, AD-IN-014, AD-IN-015, AD-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| AD-DLG-005 | AD-P-03 | AD-F-012 | Download or print | AD-IN-012, AD-IN-013, AD-IN-014, AD-IN-015, AD-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| AD-DLG-006 | AD-P-04 | AD-F-015 | Request authorized reissue | AD-IN-017, AD-IN-018, AD-IN-019, AD-IN-020, AD-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| AD-DLG-007 | AD-P-04 | AD-F-016 | Supersede or revoke previous card | AD-IN-017, AD-IN-018, AD-IN-019, AD-IN-020, AD-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| AD-DLG-008 | AD-P-04 | AD-F-017 | Serve student portal | AD-IN-017, AD-IN-018, AD-IN-019, AD-IN-020, AD-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

## Common states
Loading, empty, invalid, denied, unavailable, stale/conflict, pending review, success, artifact not ready, failed and retry. No success before confirmed service result.

## R2 critical action placement and guard states

AD-F-007 preview schedule revision and photo readiness; AD-F-010 exact eligible selection; AD-F-014 impact list; AD-F-016 authorized replacement/revoke reason, new document number and unchanged prior artifact.

Use existing shell, typography, logo, CSS and responsive rules. Form controls are action-specific per Step 04 R2 matrix. Show only authorized actions; server independently denies unauthorized requests. Pending/invalid/stale/denied/empty/ready are distinct states; retain safe form values after validation failure, never echo secrets. Confirm mutation with exact selected revision and receipt; no success before commit. Dialog focus returns to triggering control; errors announced and keyboard accessible.
