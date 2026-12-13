> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M27-05 — Student Promotion: Output Specification

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

| ID | Page | Output projection / report columns | Canonical service | Visibility and revision | Function IDs |
| --- | --- | --- | --- | --- | --- |
| PR-OUT-001 | PR-P-01 | Source/target year and mapping, published result reference, deterministic roll rule | M27 planning | authorized exact revision; filters and state displayed; private if sensitive | PR-F-001, PR-F-002, PR-F-003, PR-F-004 |
| PR-OUT-002 | PR-P-02 | Candidate recommendation, promote/repeat/graduate/exception, override reason | M27 candidate service | authorized exact revision; filters and state displayed; private if sensitive | PR-F-005, PR-F-006, PR-F-007, PR-F-008, PR-F-009 |
| PR-OUT-003 | PR-P-03 | Target placement/subjects, projected capacity, new roll preview and conflicts | M27/M06/M12 | authorized exact revision; filters and state displayed; private if sensitive | PR-F-010, PR-F-011, PR-F-012, PR-F-013 |
| PR-OUT-004 | PR-P-04 | Approval and execution receipt, per-selected outcome, explicit rollback/failed status | M27 approval with M06 | authorized exact revision; filters and state displayed; private if sensitive | PR-F-014, PR-F-015, PR-F-016, PR-F-017, PR-F-018 |
| PR-OUT-005 | PR-P-05 | Historical old/new enrollment link, corrections, promoted/repeat/graduated and exception reports | M27 history with M06 | authorized exact revision; filters and state displayed; private if sensitive | PR-F-019, PR-F-020, PR-F-021, PR-F-022, PR-F-023 |

## Output behavior

- Counts use authorized source rows, explicit denominator and snapshot time; zero vs empty/unavailable distinguished.
- Exports inherit filters and exact revision; spreadsheet cells escaped against formula injection; files private, checksum/expiry/retention policy at 00.06/00.07.
- Pending artifacts display not ready; no synthetic rows or cross-tenant data.

## Traceability
| Function | Output ID |
| --- | --- |
| PR-F-001 | PR-OUT-001 |
| PR-F-002 | PR-OUT-001 |
| PR-F-003 | PR-OUT-001 |
| PR-F-004 | PR-OUT-001 |
| PR-F-005 | PR-OUT-002 |
| PR-F-006 | PR-OUT-002 |
| PR-F-007 | PR-OUT-002 |
| PR-F-008 | PR-OUT-002 |
| PR-F-009 | PR-OUT-002 |
| PR-F-010 | PR-OUT-003 |
| PR-F-011 | PR-OUT-003 |
| PR-F-012 | PR-OUT-003 |
| PR-F-013 | PR-OUT-003 |
| PR-F-014 | PR-OUT-004 |
| PR-F-015 | PR-OUT-004 |
| PR-F-016 | PR-OUT-004 |
| PR-F-017 | PR-OUT-004 |
| PR-F-018 | PR-OUT-004 |
| PR-F-019 | PR-OUT-005 |
| PR-F-020 | PR-OUT-005 |
| PR-F-021 | PR-OUT-005 |
| PR-F-022 | PR-OUT-005 |
| PR-F-023 | PR-OUT-005 |

## R2 action outputs (new IDs, original group IDs retained)

| Output ID | Function | Group | Payload or receipt | Access |
| --- | --- | --- | --- | --- |
| PR-AO-001 | PR-F-001 | PR-OUT-001 | Draft batch ID and effective date | M27 planning; exact action permission and source revision |
| PR-AO-002 | PR-F-002 | PR-OUT-001 | Source/target class mapping or invalid mapping | M27 planning; exact action permission and source revision |
| PR-AO-003 | PR-F-003 | PR-OUT-001 | Approved deterministic roll rule candidate | M27 planning; exact action permission and source revision |
| PR-AO-004 | PR-F-004 | PR-OUT-001 | Published applicable result batch reference | M27 planning; exact action permission and source revision |
| PR-AO-005 | PR-F-005 | PR-OUT-002 | Recommendations and exception reasons | M27 candidate service; exact action permission and source revision |
| PR-AO-006 | PR-F-006 | PR-OUT-002 | Selected source enrollments and count | M27 candidate service; exact action permission and source revision |
| PR-AO-007 | PR-F-007 | PR-OUT-002 | Override request and reason | M27 candidate service; exact action permission and source revision |
| PR-AO-008 | PR-F-008 | PR-OUT-002 | Repeat/graduate outcome and placement requirement | M27 candidate service; exact action permission and source revision |
| PR-AO-009 | PR-F-009 | PR-OUT-002 | Exceptions and blockers by candidate | M27 candidate service; exact action permission and source revision |
| PR-AO-010 | PR-F-010 | PR-OUT-003 | Target section validity and reservation-aware vacancy | M27/M06/M12; exact action permission and source revision |
| PR-AO-011 | PR-F-011 | PR-OUT-003 | Approved required/optional subject combination | M27/M06/M12; exact action permission and source revision |
| PR-AO-012 | PR-F-012 | PR-OUT-003 | Deterministic proposed rolls and duplicates | M27/M06/M12; exact action permission and source revision |
| PR-AO-013 | PR-F-013 | PR-OUT-003 | Selected plan validation and fingerprint | M27/M06/M12; exact action permission and source revision |
| PR-AO-014 | PR-F-014 | PR-OUT-004 | Submitted plan revision and hash | M27 approval with M06; exact action permission and source revision |
| PR-AO-015 | PR-F-015 | PR-OUT-004 | Approval decision for exact frozen plan | M27 approval with M06; exact action permission and source revision |
| PR-AO-016 | PR-F-016 | PR-OUT-004 | Atomic committed enrollment links or failure receipt | M27 approval with M06; exact action permission and source revision |
| PR-AO-017 | PR-F-017 | PR-OUT-004 | Prior receipt or retry result with no duplicates | M27 approval with M06; exact action permission and source revision |
| PR-AO-018 | PR-F-018 | PR-OUT-004 | Rollback/failure details and retry eligibility | M27 approval with M06; exact action permission and source revision |
| PR-AO-019 | PR-F-019 | PR-OUT-005 | Immutable historical source/target enrollment link | M27 history with M06; exact action permission and source revision |
| PR-AO-020 | PR-F-020 | PR-OUT-005 | Authorized correction request and impact | M27 history with M06; exact action permission and source revision |
| PR-AO-021 | PR-F-021 | PR-OUT-005 | New correction record and safe M06 outcome | M27 history with M06; exact action permission and source revision |
| PR-AO-022 | PR-F-022 | PR-OUT-005 | Promotion/repeat/graduation and exception rows | M27 history with M06; exact action permission and source revision |
| PR-AO-023 | PR-F-023 | PR-OUT-005 | Scoped export artifact and filters | M27 history with M06; exact action permission and source revision |
