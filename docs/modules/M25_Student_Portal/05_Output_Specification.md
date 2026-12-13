> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M25-05 — Student Portal: Output Specification

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

| ID | Page | Output projection / report columns | Canonical service | Visibility and revision | Function IDs |
| --- | --- | --- | --- | --- | --- |
| STP-OUT-001 | STP-P-01 | Own profile, class/roll/subjects and academic history | M05/M06 portal facade | authorized exact revision; filters and state displayed; private if sensitive | STP-F-001, STP-F-002, STP-F-003, STP-F-004 |
| STP-OUT-002 | STP-P-02 | Own published routine, syllabus and relevant notices | M13/M14/M02 shared read | authorized exact revision; filters and state displayed; private if sensitive | STP-F-005, STP-F-006, STP-F-007 |
| STP-OUT-003 | STP-P-03 | Own published exam schedule/roll, admit card status/download, published seat | M20/M23/M24 shared read | authorized exact revision; filters and state displayed; private if sensitive | STP-F-008, STP-F-009, STP-F-010 |
| STP-OUT-004 | STP-P-04 | Own published result, allowed history, marksheet status/download | M21/M22 shared read | authorized exact revision; filters and state displayed; private if sensitive | STP-F-011, STP-F-012, STP-F-013 |
| STP-OUT-005 | STP-P-05 | Password change outcome and language preference; no password echoed | M05 shared account service | authorized exact revision; filters and state displayed; private if sensitive | STP-F-014, STP-F-015, STP-F-016 |

## Output behavior

- Counts use authorized source rows, explicit denominator and snapshot time; zero vs empty/unavailable distinguished.
- Exports inherit filters and exact revision; spreadsheet cells escaped against formula injection; files private, checksum/expiry/retention policy at 00.06/00.07.
- Pending artifacts display not ready; no synthetic rows or cross-tenant data.

## Traceability
| Function | Output ID |
| --- | --- |
| STP-F-001 | STP-OUT-001 |
| STP-F-002 | STP-OUT-001 |
| STP-F-003 | STP-OUT-001 |
| STP-F-004 | STP-OUT-001 |
| STP-F-005 | STP-OUT-002 |
| STP-F-006 | STP-OUT-002 |
| STP-F-007 | STP-OUT-002 |
| STP-F-008 | STP-OUT-003 |
| STP-F-009 | STP-OUT-003 |
| STP-F-010 | STP-OUT-003 |
| STP-F-011 | STP-OUT-004 |
| STP-F-012 | STP-OUT-004 |
| STP-F-013 | STP-OUT-004 |
| STP-F-014 | STP-OUT-005 |
| STP-F-015 | STP-OUT-005 |
| STP-F-016 | STP-OUT-005 |

## R2 action outputs (new IDs, original group IDs retained)

| Output ID | Function | Group | Payload or receipt | Access |
| --- | --- | --- | --- | --- |
| STP-AO-001 | STP-F-001 | STP-OUT-001 | M05 session with server-bound student identity | M05 auth / M06 identity; exact action permission and source revision |
| STP-AO-002 | STP-F-002 | STP-OUT-001 | Own allowed profile projection | M06 student profile; exact action permission and source revision |
| STP-AO-003 | STP-F-003 | STP-OUT-001 | Own historical enrollments | M06 enrollment history; exact action permission and source revision |
| STP-AO-004 | STP-F-004 | STP-OUT-001 | Own enrolled subject list | M06 student subjects; exact action permission and source revision |
| STP-AO-005 | STP-F-005 | STP-OUT-002 | Published effective class routine | M14 published routine; exact action permission and source revision |
| STP-AO-006 | STP-F-006 | STP-OUT-002 | Published applicable syllabus | M13 published syllabus; exact action permission and source revision |
| STP-AO-007 | STP-F-007 | STP-OUT-002 | Relevant published notices | M02 notices; exact action permission and source revision |
| STP-AO-008 | STP-F-008 | STP-OUT-003 | Own published exam schedule and roll | M20 examination; exact action permission and source revision |
| STP-AO-009 | STP-F-009 | STP-OUT-003 | Own eligible authorized admit PDF or denial | M23 admit card; exact action permission and source revision |
| STP-AO-010 | STP-F-010 | STP-OUT-003 | Own published room/seat only | M24 seat plan; exact action permission and source revision |
| STP-AO-011 | STP-F-011 | STP-OUT-004 | Own published result and version | M21 published result; exact action permission and source revision |
| STP-AO-012 | STP-F-012 | STP-OUT-004 | Own authorized current or explicitly allowed marksheet | M22 marksheet; exact action permission and source revision |
| STP-AO-013 | STP-F-013 | STP-OUT-004 | Own permitted historical results | M21 historical result; exact action permission and source revision |
| STP-AO-014 | STP-F-014 | STP-OUT-005 | M05 password-change outcome; no echo | M05 password; exact action permission and source revision |
| STP-AO-015 | STP-F-015 | STP-OUT-005 | Saved language preference | M05 preferences; exact action permission and source revision |
| STP-AO-016 | STP-F-016 | STP-OUT-005 | Session termination outcome | M05 session; exact action permission and source revision |
