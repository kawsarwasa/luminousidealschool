> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M20-09 — Examination Management: UI UX Wireframe

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Design baseline
Original dashboard shell/logo/CSS authoritative, no new palette. Portal responsive navigation only for granted routes. Keyboard labels, focus restoration, table captions, narrow screen scrolling, explicit errors and retry, no meaning by color alone.

### EX-P-01 — Exam setup

```text
Original shell / breadcrumb / authorized page title
┌ Context: academic year / exam type / status
├ Source revision + status + scoped list
├ Workspace: EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006
├ Inputs: EX-IN-001, EX-IN-002, EX-IN-003, EX-IN-004, EX-IN-005, EX-IN-006, EX-IN-007, EX-IN-008, EX-IN-009, EX-IN-010, EX-IN-011, EX-IN-012, EX-IN-013, EX-IN-014, EX-IN-015, EX-IN-016, EX-IN-017, EX-IN-018, EX-IN-019, EX-IN-020, EX-IN-021
└ Output: EX-OUT-001 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Exam/type list, academic scope, subject full/component marks, pass/grading/syllabus versions, validation errors.

### EX-P-02 — Exam timetable

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / class / date / shift
├ Source revision + status + scoped list
├ Workspace: EX-F-007, EX-F-008, EX-F-009, EX-F-010, EX-F-011
├ Inputs: EX-IN-022, EX-IN-023, EX-IN-024, EX-IN-025, EX-IN-026, EX-IN-027, EX-IN-028, EX-IN-029, EX-IN-030
└ Output: EX-OUT-002 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Date/session timetable, actual interval, conflict details, approved revision and affected artifacts.

### EX-P-03 — Candidates and exam rolls

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / class / section / eligibility
├ Source revision + status + scoped list
├ Workspace: EX-F-012, EX-F-013, EX-F-014, EX-F-015, EX-F-016
├ Inputs: EX-IN-031, EX-IN-032, EX-IN-033, EX-IN-034, EX-IN-035, EX-IN-036
└ Output: EX-OUT-003 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Candidate roster, historical enrollment/class/subject, eligibility, exam roll, duplicate issues.

### EX-P-04 — Paper and duties

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / subject / room / duty date
├ Source revision + status + scoped list
├ Workspace: EX-F-017, EX-F-018, EX-F-019, EX-F-020
├ Inputs: EX-IN-037, EX-IN-038, EX-IN-039, EX-IN-040, EX-IN-041, EX-IN-042, EX-IN-043
└ Output: EX-OUT-004 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Paper version/status (key excluded), room/duty list, overlap warning.

### EX-P-05 — Marks workspace

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / class / section / subject / component
├ Source revision + status + scoped list
├ Workspace: EX-F-021, EX-F-022, EX-F-023, EX-F-024, EX-F-025
├ Inputs: EX-IN-044, EX-IN-045, EX-IN-046, EX-IN-047, EX-IN-048, EX-IN-049, EX-IN-050, EX-IN-051
└ Output: EX-OUT-005 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Marks grid with status and null/zero separate, max/obtained, import preview, row errors, completion counts.

### EX-P-06 — Marks review and correction

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / subject / class / approval status
├ Source revision + status + scoped list
├ Workspace: EX-F-026, EX-F-027, EX-F-028, EX-F-029, EX-F-030, EX-F-031
├ Inputs: EX-IN-052, EX-IN-053, EX-IN-054, EX-IN-055, EX-IN-056, EX-IN-057
└ Output: EX-OUT-006 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Review fingerprint, decision/comments/reviewer/time, correction old/new value/status, pending impact.

### EX-P-07 — Examination reports

```text
Original shell / breadcrumb / authorized page title
┌ Context: year / exam / class / subject / status
├ Source revision + status + scoped list
├ Workspace: EX-F-032, EX-F-033, EX-F-034
├ Inputs: EX-IN-058, EX-IN-059, EX-IN-060, EX-IN-061
└ Output: EX-OUT-007 / feedback / retry
```

Desktop table or form, narrow screen stacked filters and accessible overflow; action dialogs preserve selected row and focus. Display: Schedule/candidate/duty reports, marks completion and corrections, scoped PDF/XLSX.

## Dialogs
| ID | Page | Function | Purpose | Candidate fields | Behavior |
| --- | --- | --- | --- | --- | --- |
| EX-DLG-001 | EX-P-01 | EX-F-001 | Manage exam types | EX-IN-001, EX-IN-002, EX-IN-003, EX-IN-004, EX-IN-005, EX-IN-006, EX-IN-007, EX-IN-008, EX-IN-009, EX-IN-010, EX-IN-011, EX-IN-012, EX-IN-013, EX-IN-014, EX-IN-015, EX-IN-016, EX-IN-017, EX-IN-018, EX-IN-019, EX-IN-020, EX-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-002 | EX-P-01 | EX-F-002 | Create exam draft | EX-IN-001, EX-IN-002, EX-IN-003, EX-IN-004, EX-IN-005, EX-IN-006, EX-IN-007, EX-IN-008, EX-IN-009, EX-IN-010, EX-IN-011, EX-IN-012, EX-IN-013, EX-IN-014, EX-IN-015, EX-IN-016, EX-IN-017, EX-IN-018, EX-IN-019, EX-IN-020, EX-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-003 | EX-P-01 | EX-F-003 | Map classes and subjects | EX-IN-001, EX-IN-002, EX-IN-003, EX-IN-004, EX-IN-005, EX-IN-006, EX-IN-007, EX-IN-008, EX-IN-009, EX-IN-010, EX-IN-011, EX-IN-012, EX-IN-013, EX-IN-014, EX-IN-015, EX-IN-016, EX-IN-017, EX-IN-018, EX-IN-019, EX-IN-020, EX-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-004 | EX-P-01 | EX-F-004 | Configure components and rules | EX-IN-001, EX-IN-002, EX-IN-003, EX-IN-004, EX-IN-005, EX-IN-006, EX-IN-007, EX-IN-008, EX-IN-009, EX-IN-010, EX-IN-011, EX-IN-012, EX-IN-013, EX-IN-014, EX-IN-015, EX-IN-016, EX-IN-017, EX-IN-018, EX-IN-019, EX-IN-020, EX-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-005 | EX-P-01 | EX-F-005 | Link syllabus | EX-IN-001, EX-IN-002, EX-IN-003, EX-IN-004, EX-IN-005, EX-IN-006, EX-IN-007, EX-IN-008, EX-IN-009, EX-IN-010, EX-IN-011, EX-IN-012, EX-IN-013, EX-IN-014, EX-IN-015, EX-IN-016, EX-IN-017, EX-IN-018, EX-IN-019, EX-IN-020, EX-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-006 | EX-P-02 | EX-F-007 | Edit manual schedule | EX-IN-022, EX-IN-023, EX-IN-024, EX-IN-025, EX-IN-026, EX-IN-027, EX-IN-028, EX-IN-029, EX-IN-030 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-007 | EX-P-02 | EX-F-008 | Generate schedule proposal | EX-IN-022, EX-IN-023, EX-IN-024, EX-IN-025, EX-IN-026, EX-IN-027, EX-IN-028, EX-IN-029, EX-IN-030 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-008 | EX-P-02 | EX-F-010 | Publish approved timetable | EX-IN-022, EX-IN-023, EX-IN-024, EX-IN-025, EX-IN-026, EX-IN-027, EX-IN-028, EX-IN-029, EX-IN-030 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-009 | EX-P-02 | EX-F-011 | Correct schedule | EX-IN-022, EX-IN-023, EX-IN-024, EX-IN-025, EX-IN-026, EX-IN-027, EX-IN-028, EX-IN-029, EX-IN-030 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-010 | EX-P-03 | EX-F-013 | Create candidate roster | EX-IN-031, EX-IN-032, EX-IN-033, EX-IN-034, EX-IN-035, EX-IN-036 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-011 | EX-P-03 | EX-F-014 | Assign exam rolls | EX-IN-031, EX-IN-032, EX-IN-033, EX-IN-034, EX-IN-035, EX-IN-036 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-012 | EX-P-03 | EX-F-015 | Map candidate subjects | EX-IN-031, EX-IN-032, EX-IN-033, EX-IN-034, EX-IN-035, EX-IN-036 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-013 | EX-P-03 | EX-F-016 | Review eligibility changes | EX-IN-031, EX-IN-032, EX-IN-033, EX-IN-034, EX-IN-035, EX-IN-036 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-014 | EX-P-04 | EX-F-017 | Assign approved paper | EX-IN-037, EX-IN-038, EX-IN-039, EX-IN-040, EX-IN-041, EX-IN-042, EX-IN-043 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-015 | EX-P-04 | EX-F-018 | Allocate rooms | EX-IN-037, EX-IN-038, EX-IN-039, EX-IN-040, EX-IN-041, EX-IN-042, EX-IN-043 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-016 | EX-P-04 | EX-F-019 | Assign examination duties | EX-IN-037, EX-IN-038, EX-IN-039, EX-IN-040, EX-IN-041, EX-IN-042, EX-IN-043 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-017 | EX-P-05 | EX-F-021 | Enter individual marks | EX-IN-044, EX-IN-045, EX-IN-046, EX-IN-047, EX-IN-048, EX-IN-049, EX-IN-050, EX-IN-051 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-018 | EX-P-05 | EX-F-022 | Enter bulk marks | EX-IN-044, EX-IN-045, EX-IN-046, EX-IN-047, EX-IN-048, EX-IN-049, EX-IN-050, EX-IN-051 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-019 | EX-P-05 | EX-F-023 | Import marks spreadsheet | EX-IN-044, EX-IN-045, EX-IN-046, EX-IN-047, EX-IN-048, EX-IN-049, EX-IN-050, EX-IN-051 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-020 | EX-P-05 | EX-F-024 | Set assessment status | EX-IN-044, EX-IN-045, EX-IN-046, EX-IN-047, EX-IN-048, EX-IN-049, EX-IN-050, EX-IN-051 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-021 | EX-P-06 | EX-F-026 | Verify marks batch | EX-IN-052, EX-IN-053, EX-IN-054, EX-IN-055, EX-IN-056, EX-IN-057 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-022 | EX-P-06 | EX-F-027 | Submit marks for approval | EX-IN-052, EX-IN-053, EX-IN-054, EX-IN-055, EX-IN-056, EX-IN-057 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-023 | EX-P-06 | EX-F-028 | Approve or reject marks | EX-IN-052, EX-IN-053, EX-IN-054, EX-IN-055, EX-IN-056, EX-IN-057 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-024 | EX-P-06 | EX-F-029 | Request marks correction | EX-IN-052, EX-IN-053, EX-IN-054, EX-IN-055, EX-IN-056, EX-IN-057 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-025 | EX-P-06 | EX-F-030 | Apply approved correction | EX-IN-052, EX-IN-053, EX-IN-054, EX-IN-055, EX-IN-056, EX-IN-057 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-026 | EX-P-07 | EX-F-034 | Export permitted reports | EX-IN-058, EX-IN-059, EX-IN-060, EX-IN-061 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

## Common states
Loading, empty, invalid, denied, unavailable, stale/conflict, pending review, success, artifact not ready, failed and retry. No success before confirmed service result.

## R2 critical action placement and guard states

EX-F-011 revision: show before/after time and affected cards/plans, reason + review required; EX-F-023 import preview rows/errors and explicit commit; EX-F-030 correction read-only approved delta, reason, prior revision and apply confirmation. No raw answer-key on paper status.

Use existing shell, typography, logo, CSS and responsive rules. Form controls are action-specific per Step 04 R2 matrix. Show only authorized actions; server independently denies unauthorized requests. Pending/invalid/stale/denied/empty/ready are distinct states; retain safe form values after validation failure, never echo secrets. Confirm mutation with exact selected revision and receipt; no success before commit. Dialog focus returns to triggering control; errors announced and keyboard accessible.
