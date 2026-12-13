> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M22-09 — Marksheet Generator: UI UX Wireframe

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Design baseline
Original dashboard shell/logo/CSS authoritative, no new palette. Portal responsive navigation only for granted routes. Keyboard labels, focus restoration, table captions, narrow screen scrolling, explicit errors and retry, no meaning by color alone.

### MS-P-01 — Marksheet selection

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / class / section / result version
├ Source revision + status + scoped list
├ Workspace: MS-F-001, MS-F-002, MS-F-003
├ Inputs: MS-IN-001, MS-IN-002, MS-IN-003, MS-IN-004
└ Output: MS-OUT-001 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Approved candidate/result list, exam/class/roll, version, eligible count.

### MS-P-02 — Template and preview

```text
Original shell / breadcrumb / authorized page title
┌ Context: template version / language / issue date
├ Source revision + status + scoped list
├ Workspace: MS-F-004, MS-F-005, MS-F-006, MS-F-007
├ Inputs: MS-IN-005, MS-IN-006, MS-IN-007, MS-IN-008, MS-IN-009, MS-IN-010
└ Output: MS-OUT-002 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Exact preview school/logo, student details, subject marks/grade/GP, total/GPA/status, template/signature.

### MS-P-03 — Issuance

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / class / batch
├ Source revision + status + scoped list
├ Workspace: MS-F-008, MS-F-009, MS-F-010, MS-F-011, MS-F-012
├ Inputs: MS-IN-011, MS-IN-012, MS-IN-013, MS-IN-014, MS-IN-015, MS-IN-016
└ Output: MS-OUT-003 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Document no/date, issue status, private PDF/print, checksum and render error.

### MS-P-04 — History and revision

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / class / document number / status
├ Source revision + status + scoped list
├ Workspace: MS-F-013, MS-F-014, MS-F-015, MS-F-016
├ Inputs: MS-IN-017, MS-IN-018, MS-IN-019, MS-IN-020, MS-IN-021
└ Output: MS-OUT-004 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Issue register, old/new lineage, current status and eligible portal download.

## Dialogs
| ID | Page | Function | Purpose | Candidate fields | Behavior |
| --- | --- | --- | --- | --- | --- |
| MS-DLG-001 | MS-P-03 | MS-F-008 | Issue individual marksheet | MS-IN-011, MS-IN-012, MS-IN-013, MS-IN-014, MS-IN-015, MS-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| MS-DLG-002 | MS-P-03 | MS-F-009 | Issue selected bulk | MS-IN-011, MS-IN-012, MS-IN-013, MS-IN-014, MS-IN-015, MS-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| MS-DLG-003 | MS-P-03 | MS-F-010 | Render PDF | MS-IN-011, MS-IN-012, MS-IN-013, MS-IN-014, MS-IN-015, MS-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| MS-DLG-004 | MS-P-03 | MS-F-011 | Retry failed artifact | MS-IN-011, MS-IN-012, MS-IN-013, MS-IN-014, MS-IN-015, MS-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| MS-DLG-005 | MS-P-03 | MS-F-012 | Print or download | MS-IN-011, MS-IN-012, MS-IN-013, MS-IN-014, MS-IN-015, MS-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| MS-DLG-006 | MS-P-04 | MS-F-014 | Request reissue | MS-IN-017, MS-IN-018, MS-IN-019, MS-IN-020, MS-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| MS-DLG-007 | MS-P-04 | MS-F-015 | Issue authorized new revision | MS-IN-017, MS-IN-018, MS-IN-019, MS-IN-020, MS-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| MS-DLG-008 | MS-P-04 | MS-F-016 | Serve portal download | MS-IN-017, MS-IN-018, MS-IN-019, MS-IN-020, MS-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

## Common states
Loading, empty, invalid, denied, unavailable, stale/conflict, pending review, success, artifact not ready, failed and retry. No success before confirmed service result.

## R2 critical action placement and guard states

MS-F-006 preview watermark not issued; MS-F-009 show selected count and fingerprint, reject stale scope; MS-F-011 retry existing issue; MS-F-015 prior/new comparison and reason. Office and portal download gates distinct.

Use existing shell, typography, logo, CSS and responsive rules. Form controls are action-specific per Step 04 R2 matrix. Show only authorized actions; server independently denies unauthorized requests. Pending/invalid/stale/denied/empty/ready are distinct states; retain safe form values after validation failure, never echo secrets. Confirm mutation with exact selected revision and receipt; no success before commit. Dialog focus returns to triggering control; errors announced and keyboard accessible.
