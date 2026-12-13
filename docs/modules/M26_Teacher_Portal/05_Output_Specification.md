> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M26-05 — Teacher Portal: Output Specification

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

| ID | Page | Output projection / report columns | Canonical service | Visibility and revision | Function IDs |
| --- | --- | --- | --- | --- | --- |
| TEP-OUT-001 | TEP-P-01 | Own profile, assigned class/subject/student list within scope | M05/M07 portal facade | authorized exact revision; filters and state displayed; private if sensitive | TEP-F-001, TEP-F-002, TEP-F-003, TEP-F-004 |
| TEP-OUT-002 | TEP-P-02 | Own routine/workload and relevant notices | M14/M07 shared read | authorized exact revision; filters and state displayed; private if sensitive | TEP-F-005, TEP-F-006, TEP-F-007 |
| TEP-OUT-003 | TEP-P-03 | Question contribution/status, authorized paper and generation outcome; key permission separate | M17/M18/M19 services | authorized exact revision; filters and state displayed; private if sensitive | TEP-F-008, TEP-F-009, TEP-F-010, TEP-F-011, TEP-F-012 |
| TEP-OUT-004 | TEP-P-04 | Own exam duties, permitted marks grid/progress/results | M20/M21 services | authorized exact revision; filters and state displayed; private if sensitive | TEP-F-013, TEP-F-014, TEP-F-015, TEP-F-016 |
| TEP-OUT-005 | TEP-P-05 | Own leave balance/status, submission outcome, preference/session outcome | M09/M05 services | authorized exact revision; filters and state displayed; private if sensitive | TEP-F-017, TEP-F-018, TEP-F-019, TEP-F-020, TEP-F-021 |

## Output behavior

- Counts use authorized source rows, explicit denominator and snapshot time; zero vs empty/unavailable distinguished.
- Exports inherit filters and exact revision; spreadsheet cells escaped against formula injection; files private, checksum/expiry/retention policy at 00.06/00.07.
- Pending artifacts display not ready; no synthetic rows or cross-tenant data.

## Traceability
| Function | Output ID |
| --- | --- |
| TEP-F-001 | TEP-OUT-001 |
| TEP-F-002 | TEP-OUT-001 |
| TEP-F-003 | TEP-OUT-001 |
| TEP-F-004 | TEP-OUT-001 |
| TEP-F-005 | TEP-OUT-002 |
| TEP-F-006 | TEP-OUT-002 |
| TEP-F-007 | TEP-OUT-002 |
| TEP-F-008 | TEP-OUT-003 |
| TEP-F-009 | TEP-OUT-003 |
| TEP-F-010 | TEP-OUT-003 |
| TEP-F-011 | TEP-OUT-003 |
| TEP-F-012 | TEP-OUT-003 |
| TEP-F-013 | TEP-OUT-004 |
| TEP-F-014 | TEP-OUT-004 |
| TEP-F-015 | TEP-OUT-004 |
| TEP-F-016 | TEP-OUT-004 |
| TEP-F-017 | TEP-OUT-005 |
| TEP-F-018 | TEP-OUT-005 |
| TEP-F-019 | TEP-OUT-005 |
| TEP-F-020 | TEP-OUT-005 |
| TEP-F-021 | TEP-OUT-005 |

## R2 action outputs (new IDs, original group IDs retained)

| Output ID | Function | Group | Payload or receipt | Access |
| --- | --- | --- | --- | --- |
| TEP-AO-001 | TEP-F-001 | TEP-OUT-001 | M05 session with active staff and grant scope | M05 auth / M07 staff identity; exact action permission and source revision |
| TEP-AO-002 | TEP-F-002 | TEP-OUT-001 | Own allowed staff profile | M07 teacher profile; exact action permission and source revision |
| TEP-AO-003 | TEP-F-003 | TEP-OUT-001 | Effective assigned class-subject pairs | M07 assignment; exact action permission and source revision |
| TEP-AO-004 | TEP-F-004 | TEP-OUT-001 | Minimal student roster in exact grant scope | M06 scoped student list / M07 grant; exact action permission and source revision |
| TEP-AO-005 | TEP-F-005 | TEP-OUT-002 | Own published routine and exceptions | M14 routine; exact action permission and source revision |
| TEP-AO-006 | TEP-F-006 | TEP-OUT-002 | Own workload by effective date | M07/M14 workload; exact action permission and source revision |
| TEP-AO-007 | TEP-F-007 | TEP-OUT-002 | Relevant published notices | M02 notices; exact action permission and source revision |
| TEP-AO-008 | TEP-F-008 | TEP-OUT-003 | M17 question draft and validation receipt | M17 question authoring; exact action permission and source revision |
| TEP-AO-009 | TEP-F-009 | TEP-OUT-003 | Own question revision and review status | M17 review status; exact action permission and source revision |
| TEP-AO-010 | TEP-F-010 | TEP-OUT-003 | M18 authorized paper draft receipt | M18 paper builder; exact action permission and source revision |
| TEP-AO-011 | TEP-F-011 | TEP-OUT-003 | M19 generation job/proposal status | M19 generator; exact action permission and source revision |
| TEP-AO-012 | TEP-F-012 | TEP-OUT-003 | Authorized paper projection; key excluded unless separately granted | M18 artifact service; exact action permission and source revision |
| TEP-AO-013 | TEP-F-013 | TEP-OUT-004 | Own exam duty list | M20 exam duties; exact action permission and source revision |
| TEP-AO-014 | TEP-F-014 | TEP-OUT-004 | M20 marks command receipt or scoped validation errors | M20 marks; exact action permission and source revision |
| TEP-AO-015 | TEP-F-015 | TEP-OUT-004 | Assigned subject marks completion projection | M20 marks progress; exact action permission and source revision |
| TEP-AO-016 | TEP-F-016 | TEP-OUT-004 | Permitted published/authorized result projection | M21 scoped results; exact action permission and source revision |
| TEP-AO-017 | TEP-F-017 | TEP-OUT-005 | Own leave balance with approved policy period | M09 leave balance; exact action permission and source revision |
| TEP-AO-018 | TEP-F-018 | TEP-OUT-005 | M09 leave request and actual status | M09 leave request; exact action permission and source revision |
| TEP-AO-019 | TEP-F-019 | TEP-OUT-005 | Own leave history and decision status | M09 leave status; exact action permission and source revision |
| TEP-AO-020 | TEP-F-020 | TEP-OUT-005 | M05 independent password/language outcomes | M05 password/preferences; exact action permission and source revision |
| TEP-AO-021 | TEP-F-021 | TEP-OUT-005 | M05 session revoked | M05 session; exact action permission and source revision |
