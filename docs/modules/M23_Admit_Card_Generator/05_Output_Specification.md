> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M23-05 — Admit Card Generator: Output Specification

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

| ID | Page | Output projection / report columns | Canonical service | Visibility and revision | Function IDs |
| --- | --- | --- | --- | --- | --- |
| AD-OUT-001 | AD-P-01 | Eligible candidate list, exam/class/roll, schedule revision | M23 issue service | authorized exact revision; filters and state displayed; private if sensitive | AD-F-001, AD-F-002, AD-F-003 |
| AD-OUT-002 | AD-P-02 | School/student/photo/roll, exam schedule/instructions, template/signature preview | M23 preview with M04 | authorized exact revision; filters and state displayed; private if sensitive | AD-F-004, AD-F-005, AD-F-006, AD-F-007, AD-F-008 |
| AD-OUT-003 | AD-P-03 | Document number/date, PDF/print, render status/checksum | M23 issue service | authorized exact revision; filters and state displayed; private if sensitive | AD-F-009, AD-F-010, AD-F-011, AD-F-012 |
| AD-OUT-004 | AD-P-04 | Issue register, impacted schedule changes, supersession/revocation and own download | M23 revision service | authorized exact revision; filters and state displayed; private if sensitive | AD-F-013, AD-F-014, AD-F-015, AD-F-016, AD-F-017 |

## Output behavior

- Counts use authorized source rows, explicit denominator and snapshot time; zero vs empty/unavailable distinguished.
- Exports inherit filters and exact revision; spreadsheet cells escaped against formula injection; files private, checksum/expiry/retention policy at 00.06/00.07.
- Pending artifacts display not ready; no synthetic rows or cross-tenant data.

## Traceability
| Function | Output ID |
| --- | --- |
| AD-F-001 | AD-OUT-001 |
| AD-F-002 | AD-OUT-001 |
| AD-F-003 | AD-OUT-001 |
| AD-F-004 | AD-OUT-002 |
| AD-F-005 | AD-OUT-002 |
| AD-F-006 | AD-OUT-002 |
| AD-F-007 | AD-OUT-002 |
| AD-F-008 | AD-OUT-002 |
| AD-F-009 | AD-OUT-003 |
| AD-F-010 | AD-OUT-003 |
| AD-F-011 | AD-OUT-003 |
| AD-F-012 | AD-OUT-003 |
| AD-F-013 | AD-OUT-004 |
| AD-F-014 | AD-OUT-004 |
| AD-F-015 | AD-OUT-004 |
| AD-F-016 | AD-OUT-004 |
| AD-F-017 | AD-OUT-004 |

## R2 action outputs (new IDs, original group IDs retained)

| Output ID | Function | Group | Payload or receipt | Access |
| --- | --- | --- | --- | --- |
| AD-AO-001 | AD-F-001 | AD-OUT-001 | Eligible candidate rows and published schedule revision | M23 issue service; exact action permission and source revision |
| AD-AO-002 | AD-F-002 | AD-OUT-001 | One selected candidate and current schedule | M23 issue service; exact action permission and source revision |
| AD-AO-003 | AD-F-003 | AD-OUT-001 | Selected eligible candidates, exclusion reasons | M23 issue service; exact action permission and source revision |
| AD-AO-004 | AD-F-004 | AD-OUT-002 | Approved template and issue date | M23 preview with M04; exact action permission and source revision |
| AD-AO-005 | AD-F-005 | AD-OUT-002 | Authorized signatory reference | M23 preview with M04; exact action permission and source revision |
| AD-AO-006 | AD-F-006 | AD-OUT-002 | Instructions and schedule-display setting | M23 preview with M04; exact action permission and source revision |
| AD-AO-007 | AD-F-007 | AD-OUT-002 | Preview pinned candidate/schedule/branding; no number | M23 preview with M04; exact action permission and source revision |
| AD-AO-008 | AD-F-008 | AD-OUT-002 | Readiness and stale/missing context warnings | M23 preview with M04; exact action permission and source revision |
| AD-AO-009 | AD-F-009 | AD-OUT-003 | Single issue record, document number, render state | M23 issue service; exact action permission and source revision |
| AD-AO-010 | AD-F-010 | AD-OUT-003 | Atomic selected card records and render states | M23 issue service; exact action permission and source revision |
| AD-AO-011 | AD-F-011 | AD-OUT-003 | PDF checksum/ready state or retryable failure | M23 issue service; exact action permission and source revision |
| AD-AO-012 | AD-F-012 | AD-OUT-003 | Authorized print/download artifact | M23 issue service; exact action permission and source revision |
| AD-AO-013 | AD-F-013 | AD-OUT-004 | Issue register, current/stale/revoked status | M23 revision service; exact action permission and source revision |
| AD-AO-014 | AD-F-014 | AD-OUT-004 | Affected card references after schedule change | M23 revision service; exact action permission and source revision |
| AD-AO-015 | AD-F-015 | AD-OUT-004 | Authorized reissue request and reason | M23 revision service; exact action permission and source revision |
| AD-AO-016 | AD-F-016 | AD-OUT-004 | Replacement issue and prior superseded/revoked status | M23 revision service; exact action permission and source revision |
| AD-AO-017 | AD-F-017 | AD-OUT-004 | Own current eligible card artifact or denial | M23 revision service; exact action permission and source revision |
