> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M20-05 — Examination Management: Output Specification

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

| ID | Page | Output projection / report columns | Canonical service | Visibility and revision | Function IDs |
| --- | --- | --- | --- | --- | --- |
| EX-OUT-001 | EX-P-01 | Exam/type list, academic scope, subject full/component marks, pass/grading/syllabus versions, validation errors | M20 exam setup | authorized exact revision; filters and state displayed; private if sensitive | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-OUT-002 | EX-P-02 | Date/session timetable, actual interval, conflict details, approved revision and affected artifacts | M20 scheduling | authorized exact revision; filters and state displayed; private if sensitive | EX-F-007, EX-F-008, EX-F-009, EX-F-010, EX-F-011 |
| EX-OUT-003 | EX-P-03 | Candidate roster, historical enrollment/class/subject, eligibility, exam roll, duplicate issues | M20 candidate service with M06 | authorized exact revision; filters and state displayed; private if sensitive | EX-F-012, EX-F-013, EX-F-014, EX-F-015, EX-F-016 |
| EX-OUT-004 | EX-P-04 | Paper version/status (key excluded), room/duty list, overlap warning | M20 paper and duty service with M18/M07 | authorized exact revision; filters and state displayed; private if sensitive | EX-F-017, EX-F-018, EX-F-019, EX-F-020 |
| EX-OUT-005 | EX-P-05 | Marks grid with status and null/zero separate, max/obtained, import preview, row errors, completion counts | M20 marks service | authorized exact revision; filters and state displayed; private if sensitive | EX-F-021, EX-F-022, EX-F-023, EX-F-024, EX-F-025 |
| EX-OUT-006 | EX-P-06 | Review fingerprint, decision/comments/reviewer/time, correction old/new value/status, pending impact | M20 approval service | authorized exact revision; filters and state displayed; private if sensitive | EX-F-026, EX-F-027, EX-F-028, EX-F-029, EX-F-030, EX-F-031 |
| EX-OUT-007 | EX-P-07 | Schedule/candidate/duty reports, marks completion and corrections, scoped PDF/XLSX | M20 reporting | authorized exact revision; filters and state displayed; private if sensitive | EX-F-032, EX-F-033, EX-F-034 |

## Output behavior

- Counts use authorized source rows, explicit denominator and snapshot time; zero vs empty/unavailable distinguished.
- Exports inherit filters and exact revision; spreadsheet cells escaped against formula injection; files private, checksum/expiry/retention policy at 00.06/00.07.
- Pending artifacts display not ready; no synthetic rows or cross-tenant data.

## Traceability
| Function | Output ID |
| --- | --- |
| EX-F-001 | EX-OUT-001 |
| EX-F-002 | EX-OUT-001 |
| EX-F-003 | EX-OUT-001 |
| EX-F-004 | EX-OUT-001 |
| EX-F-005 | EX-OUT-001 |
| EX-F-006 | EX-OUT-001 |
| EX-F-007 | EX-OUT-002 |
| EX-F-008 | EX-OUT-002 |
| EX-F-009 | EX-OUT-002 |
| EX-F-010 | EX-OUT-002 |
| EX-F-011 | EX-OUT-002 |
| EX-F-012 | EX-OUT-003 |
| EX-F-013 | EX-OUT-003 |
| EX-F-014 | EX-OUT-003 |
| EX-F-015 | EX-OUT-003 |
| EX-F-016 | EX-OUT-003 |
| EX-F-017 | EX-OUT-004 |
| EX-F-018 | EX-OUT-004 |
| EX-F-019 | EX-OUT-004 |
| EX-F-020 | EX-OUT-004 |
| EX-F-021 | EX-OUT-005 |
| EX-F-022 | EX-OUT-005 |
| EX-F-023 | EX-OUT-005 |
| EX-F-024 | EX-OUT-005 |
| EX-F-025 | EX-OUT-005 |
| EX-F-026 | EX-OUT-006 |
| EX-F-027 | EX-OUT-006 |
| EX-F-028 | EX-OUT-006 |
| EX-F-029 | EX-OUT-006 |
| EX-F-030 | EX-OUT-006 |
| EX-F-031 | EX-OUT-006 |
| EX-F-032 | EX-OUT-007 |
| EX-F-033 | EX-OUT-007 |
| EX-F-034 | EX-OUT-007 |

## R2 action outputs (new IDs, original group IDs retained)

| Output ID | Function | Group | Payload or receipt | Access |
| --- | --- | --- | --- | --- |
| EX-AO-001 | EX-F-001 | EX-OUT-001 | Exam type ID, name, lifecycle and reference warning | M20 exam setup; exact action permission and source revision |
| EX-AO-002 | EX-F-002 | EX-OUT-001 | Draft exam ID, dates, status | M20 exam setup; exact action permission and source revision |
| EX-AO-003 | EX-F-003 | EX-OUT-001 | Exam class and subject IDs, rejected combinations | M20 exam setup; exact action permission and source revision |
| EX-AO-004 | EX-F-004 | EX-OUT-001 | Component total, full marks, pinned rules and duration | M20 exam setup; exact action permission and source revision |
| EX-AO-005 | EX-F-005 | EX-OUT-001 | Exact syllabus link or mismatch issue | M20 exam setup; exact action permission and source revision |
| EX-AO-006 | EX-F-006 | EX-OUT-001 | Scoped exam subject context and revision (no question content) | M20 exam setup; exact action permission and source revision |
| EX-AO-007 | EX-F-007 | EX-OUT-002 | Schedule draft row and collision details | M20 scheduling; exact action permission and source revision |
| EX-AO-008 | EX-F-008 | EX-OUT-002 | Job proposal, unassigned subjects, solver status | M20 scheduling; exact action permission and source revision |
| EX-AO-009 | EX-F-009 | EX-OUT-002 | Interval conflicts by resource and schedule ID | M20 scheduling; exact action permission and source revision |
| EX-AO-010 | EX-F-010 | EX-OUT-002 | Current published timetable revision and receipt | M20 scheduling; exact action permission and source revision |
| EX-AO-011 | EX-F-011 | EX-OUT-002 | New revision and affected cards/plans | M20 scheduling; exact action permission and source revision |
| EX-AO-012 | EX-F-012 | EX-OUT-003 | Eligible enrollment preview and excluded reasons | M20 candidate service with M06; exact action permission and source revision |
| EX-AO-013 | EX-F-013 | EX-OUT-003 | Candidate IDs, created count and receipt | M20 candidate service with M06; exact action permission and source revision |
| EX-AO-014 | EX-F-014 | EX-OUT-003 | Exam roll assignments and duplicate issues | M20 candidate service with M06; exact action permission and source revision |
| EX-AO-015 | EX-F-015 | EX-OUT-003 | Candidate subject mapping and exclusions | M20 candidate service with M06; exact action permission and source revision |
| EX-AO-016 | EX-F-016 | EX-OUT-003 | Eligibility decision, dependent-record impacts | M20 candidate service with M06; exact action permission and source revision |
| EX-AO-017 | EX-F-017 | EX-OUT-004 | Approved paper assignment reference, no key | M20 paper and duty service with M18/M07; exact action permission and source revision |
| EX-AO-018 | EX-F-018 | EX-OUT-004 | Room allocation/booking conflict | M20 paper and duty service with M18/M07; exact action permission and source revision |
| EX-AO-019 | EX-F-019 | EX-OUT-004 | Duty assignment and teacher conflict | M20 paper and duty service with M18/M07; exact action permission and source revision |
| EX-AO-020 | EX-F-020 | EX-OUT-004 | Scoped duty/assignment status | M20 paper and duty service with M18/M07; exact action permission and source revision |
| EX-AO-021 | EX-F-021 | EX-OUT-005 | Saved component value/status and revision | M20 marks service; exact action permission and source revision |
| EX-AO-022 | EX-F-022 | EX-OUT-005 | Bulk row receipt and per-row validation | M20 marks service; exact action permission and source revision |
| EX-AO-023 | EX-F-023 | EX-OUT-005 | Import preview, errors, committed batch status | M20 marks service; exact action permission and source revision |
| EX-AO-024 | EX-F-024 | EX-OUT-005 | Assessment status and null/zero validation | M20 marks service; exact action permission and source revision |
| EX-AO-025 | EX-F-025 | EX-OUT-005 | Marks entered/missing/absent/withheld counts | M20 marks service; exact action permission and source revision |
| EX-AO-026 | EX-F-026 | EX-OUT-006 | Verification issues and snapshot hash | M20 approval service; exact action permission and source revision |
| EX-AO-027 | EX-F-027 | EX-OUT-006 | Submitted approval request and snapshot hash | M20 approval service; exact action permission and source revision |
| EX-AO-028 | EX-F-028 | EX-OUT-006 | Decision and approved snapshot reference | M20 approval service; exact action permission and source revision |
| EX-AO-029 | EX-F-029 | EX-OUT-006 | Correction request, affected records | M20 approval service; exact action permission and source revision |
| EX-AO-030 | EX-F-030 | EX-OUT-006 | Approved correction receipt and new revision (values from approved correction) | M20 approval service; exact action permission and source revision |
| EX-AO-031 | EX-F-031 | EX-OUT-006 | Authorized approved component snapshot, hash and rule refs | M20 approval service; exact action permission and source revision |
| EX-AO-032 | EX-F-032 | EX-OUT-007 | Schedule, candidate/roll and duty report rows | M20 reporting; exact action permission and source revision |
| EX-AO-033 | EX-F-033 | EX-OUT-007 | Marks completion and correction history | M20 reporting; exact action permission and source revision |
| EX-AO-034 | EX-F-034 | EX-OUT-007 | Scoped PDF/Excel artifact status and reference | M20 reporting; exact action permission and source revision |
