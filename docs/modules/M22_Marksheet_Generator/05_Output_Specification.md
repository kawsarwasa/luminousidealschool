> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M22-05 — Marksheet Generator: Output Specification

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

| ID | Page | Output projection / report columns | Canonical service | Visibility and revision | Function IDs |
| --- | --- | --- | --- | --- | --- |
| MS-OUT-001 | MS-P-01 | Approved candidate/result list, exam/class/roll, version, eligible count | M22 issue service | authorized exact revision; filters and state displayed; private if sensitive | MS-F-001, MS-F-002, MS-F-003 |
| MS-OUT-002 | MS-P-02 | Exact preview school/logo, student details, subject marks/grade/GP, total/GPA/status, template/signature | M22 preview with M04 | authorized exact revision; filters and state displayed; private if sensitive | MS-F-004, MS-F-005, MS-F-006, MS-F-007 |
| MS-OUT-003 | MS-P-03 | Document no/date, issue status, private PDF/print, checksum and render error | M22 issue service | authorized exact revision; filters and state displayed; private if sensitive | MS-F-008, MS-F-009, MS-F-010, MS-F-011, MS-F-012 |
| MS-OUT-004 | MS-P-04 | Issue register, old/new lineage, current status and eligible portal download | M22 revision service | authorized exact revision; filters and state displayed; private if sensitive | MS-F-013, MS-F-014, MS-F-015, MS-F-016 |

## Output behavior

- Counts use authorized source rows, explicit denominator and snapshot time; zero vs empty/unavailable distinguished.
- Exports inherit filters and exact revision; spreadsheet cells escaped against formula injection; files private, checksum/expiry/retention policy at 00.06/00.07.
- Pending artifacts display not ready; no synthetic rows or cross-tenant data.

## Traceability
| Function | Output ID |
| --- | --- |
| MS-F-001 | MS-OUT-001 |
| MS-F-002 | MS-OUT-001 |
| MS-F-003 | MS-OUT-001 |
| MS-F-004 | MS-OUT-002 |
| MS-F-005 | MS-OUT-002 |
| MS-F-006 | MS-OUT-002 |
| MS-F-007 | MS-OUT-002 |
| MS-F-008 | MS-OUT-003 |
| MS-F-009 | MS-OUT-003 |
| MS-F-010 | MS-OUT-003 |
| MS-F-011 | MS-OUT-003 |
| MS-F-012 | MS-OUT-003 |
| MS-F-013 | MS-OUT-004 |
| MS-F-014 | MS-OUT-004 |
| MS-F-015 | MS-OUT-004 |
| MS-F-016 | MS-OUT-004 |

## R2 action outputs (new IDs, original group IDs retained)

| Output ID | Function | Group | Payload or receipt | Access |
| --- | --- | --- | --- | --- |
| MS-AO-001 | MS-F-001 | MS-OUT-001 | Eligible approved result list and source versions | M22 issue service; exact action permission and source revision |
| MS-AO-002 | MS-F-002 | MS-OUT-001 | One selected eligible result | M22 issue service; exact action permission and source revision |
| MS-AO-003 | MS-F-003 | MS-OUT-001 | Selected result IDs and ineligible exceptions | M22 issue service; exact action permission and source revision |
| MS-AO-004 | MS-F-004 | MS-OUT-002 | Template version, language and effective issue date | M22 preview with M04; exact action permission and source revision |
| MS-AO-005 | MS-F-005 | MS-OUT-002 | Authorized signatory reference or missing authority | M22 preview with M04; exact action permission and source revision |
| MS-AO-006 | MS-F-006 | MS-OUT-002 | Preview fields and fingerprint; no issue number | M22 preview with M04; exact action permission and source revision |
| MS-AO-007 | MS-F-007 | MS-OUT-002 | Ready/not ready and missing snapshot fields | M22 preview with M04; exact action permission and source revision |
| MS-AO-008 | MS-F-008 | MS-OUT-003 | Single issue record, number, render pending state | M22 issue service; exact action permission and source revision |
| MS-AO-009 | MS-F-009 | MS-OUT-003 | Atomic selected issue IDs and render statuses | M22 issue service; exact action permission and source revision |
| MS-AO-010 | MS-F-010 | MS-OUT-003 | Private artifact checksum or render error | M22 issue service; exact action permission and source revision |
| MS-AO-011 | MS-F-011 | MS-OUT-003 | Same issue and artifact retry outcome | M22 issue service; exact action permission and source revision |
| MS-AO-012 | MS-F-012 | MS-OUT-003 | Authorized artifact bytes/print status | M22 issue service; exact action permission and source revision |
| MS-AO-013 | MS-F-013 | MS-OUT-004 | Issue history with superseded state | M22 revision service; exact action permission and source revision |
| MS-AO-014 | MS-F-014 | MS-OUT-004 | Reissue request and dependency impact | M22 revision service; exact action permission and source revision |
| MS-AO-015 | MS-F-015 | MS-OUT-004 | New issue number, old lineage retained | M22 revision service; exact action permission and source revision |
| MS-AO-016 | MS-F-016 | MS-OUT-004 | Own published current permitted PDF or denial | M22 revision service; exact action permission and source revision |
