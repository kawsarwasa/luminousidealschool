> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M24-05 — Automatic Seat Plan: Output Specification

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

| ID | Page | Output projection / report columns | Canonical service | Visibility and revision | Function IDs |
| --- | --- | --- | --- | --- | --- |
| SP-OUT-001 | SP-P-01 | Approved layout version, seat labels and availability, room capacity | M24 layout with M12 | authorized exact revision; filters and state displayed; private if sensitive | SP-F-001, SP-F-002, SP-F-003 |
| SP-OUT-002 | SP-P-02 | Session candidate count, effective room seats, shortage, approved mixing/lock policy | M24 planning | authorized exact revision; filters and state displayed; private if sensitive | SP-F-004, SP-F-005, SP-F-006, SP-F-007, SP-F-008 |
| SP-OUT-003 | SP-P-03 | Grid candidate/seat, unassigned list, utilization, job outcome, conflicts | M24 generation | authorized exact revision; filters and state displayed; private if sensitive | SP-F-009, SP-F-010, SP-F-011, SP-F-012, SP-F-013, SP-F-014 |
| SP-OUT-004 | SP-P-04 | Plan approval/publication status, current revision, change impact | M24 approval | authorized exact revision; filters and state displayed; private if sensitive | SP-F-015, SP-F-016, SP-F-017, SP-F-018 |
| SP-OUT-005 | SP-P-05 | Room grid, own seat, door sheet, bench slip, invigilator sheet, scoped PDF/print | M24 reporting | authorized exact revision; filters and state displayed; private if sensitive | SP-F-019, SP-F-020, SP-F-021, SP-F-022, SP-F-023 |

## Output behavior

- Counts use authorized source rows, explicit denominator and snapshot time; zero vs empty/unavailable distinguished.
- Exports inherit filters and exact revision; spreadsheet cells escaped against formula injection; files private, checksum/expiry/retention policy at 00.06/00.07.
- Pending artifacts display not ready; no synthetic rows or cross-tenant data.

## Traceability
| Function | Output ID |
| --- | --- |
| SP-F-001 | SP-OUT-001 |
| SP-F-002 | SP-OUT-001 |
| SP-F-003 | SP-OUT-001 |
| SP-F-004 | SP-OUT-002 |
| SP-F-005 | SP-OUT-002 |
| SP-F-006 | SP-OUT-002 |
| SP-F-007 | SP-OUT-002 |
| SP-F-008 | SP-OUT-002 |
| SP-F-009 | SP-OUT-003 |
| SP-F-010 | SP-OUT-003 |
| SP-F-011 | SP-OUT-003 |
| SP-F-012 | SP-OUT-003 |
| SP-F-013 | SP-OUT-003 |
| SP-F-014 | SP-OUT-003 |
| SP-F-015 | SP-OUT-004 |
| SP-F-016 | SP-OUT-004 |
| SP-F-017 | SP-OUT-004 |
| SP-F-018 | SP-OUT-004 |
| SP-F-019 | SP-OUT-005 |
| SP-F-020 | SP-OUT-005 |
| SP-F-021 | SP-OUT-005 |
| SP-F-022 | SP-OUT-005 |
| SP-F-023 | SP-OUT-005 |

## R2 action outputs (new IDs, original group IDs retained)

| Output ID | Function | Group | Payload or receipt | Access |
| --- | --- | --- | --- | --- |
| SP-AO-001 | SP-F-001 | SP-OUT-001 | Draft room layout and unique seat coordinates | M24 layout with M12; exact action permission and source revision |
| SP-AO-002 | SP-F-002 | SP-OUT-001 | Availability revision; affected assignments warning | M24 layout with M12; exact action permission and source revision |
| SP-AO-003 | SP-F-003 | SP-OUT-001 | Approved/rejected layout revision and issue list | M24 layout with M12; exact action permission and source revision |
| SP-AO-004 | SP-F-004 | SP-OUT-002 | Deduplicated eligible candidates and exact schedule set | M24 planning; exact action permission and source revision |
| SP-AO-005 | SP-F-005 | SP-OUT-002 | Available rooms/layout versions and conflict list | M24 planning; exact action permission and source revision |
| SP-AO-006 | SP-F-006 | SP-OUT-002 | Validated hard/soft allocation policy snapshot | M24 planning; exact action permission and source revision |
| SP-AO-007 | SP-F-007 | SP-OUT-002 | Restricted special seat requirement and feasibility | M24 planning; exact action permission and source revision |
| SP-AO-008 | SP-F-008 | SP-OUT-002 | Effective capacity, candidate count and shortage | M24 planning; exact action permission and source revision |
| SP-AO-009 | SP-F-009 | SP-OUT-003 | Generation job status and draft assignment set | M24 generation; exact action permission and source revision |
| SP-AO-010 | SP-F-010 | SP-OUT-003 | Unallocated candidates and blocking constraints | M24 generation; exact action permission and source revision |
| SP-AO-011 | SP-F-011 | SP-OUT-003 | Locked assignment IDs and revision | M24 generation; exact action permission and source revision |
| SP-AO-012 | SP-F-012 | SP-OUT-003 | Changed seat pair or collision rejection | M24 generation; exact action permission and source revision |
| SP-AO-013 | SP-F-013 | SP-OUT-003 | New draft preserving locked assignments | M24 generation; exact action permission and source revision |
| SP-AO-014 | SP-F-014 | SP-OUT-003 | Validation findings and publish readiness | M24 generation; exact action permission and source revision |
| SP-AO-015 | SP-F-015 | SP-OUT-004 | Submitted plan revision and fingerprint | M24 approval; exact action permission and source revision |
| SP-AO-016 | SP-F-016 | SP-OUT-004 | Review decision and approval reference | M24 approval; exact action permission and source revision |
| SP-AO-017 | SP-F-017 | SP-OUT-004 | Published plan and current revision receipt | M24 approval; exact action permission and source revision |
| SP-AO-018 | SP-F-018 | SP-OUT-004 | New draft revision and affected artifacts | M24 approval; exact action permission and source revision |
| SP-AO-019 | SP-F-019 | SP-OUT-005 | Room grid and utilization with denominator | M24 reporting; exact action permission and source revision |
| SP-AO-020 | SP-F-020 | SP-OUT-005 | Authorized candidate seat location | M24 reporting; exact action permission and source revision |
| SP-AO-021 | SP-F-021 | SP-OUT-005 | Door/bench artifact status and reference | M24 reporting; exact action permission and source revision |
| SP-AO-022 | SP-F-022 | SP-OUT-005 | Invigilator sheet with scoped duty data | M24 reporting; exact action permission and source revision |
| SP-AO-023 | SP-F-023 | SP-OUT-005 | Authorized PDF/print result | M24 reporting; exact action permission and source revision |
