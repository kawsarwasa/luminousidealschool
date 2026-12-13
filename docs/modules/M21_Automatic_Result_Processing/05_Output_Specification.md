> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M21-05 — Automatic Result Processing: Output Specification

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

| ID | Page | Output projection / report columns | Canonical service | Visibility and revision | Function IDs |
| --- | --- | --- | --- | --- | --- |
| RP-OUT-001 | RP-P-01 | Batch readiness, source hash, rule versions, candidate count and blockers | M21 result processing | authorized exact revision; filters and state displayed; private if sensitive | RP-F-001, RP-F-002, RP-F-003, RP-F-004 |
| RP-OUT-002 | RP-P-02 | Subject total/percentage/grade/GP/pass, component status, overall total/GPA/status, exceptions | M21 calculation | authorized exact revision; filters and state displayed; private if sensitive | RP-F-005, RP-F-006, RP-F-007, RP-F-008, RP-F-009, RP-F-010, RP-F-011 |
| RP-OUT-003 | RP-P-03 | Individual/tabulation, subject distributions, evaluated/excluded counts, optional merit, scoped PDF/XLSX | M21 reporting | authorized exact revision; filters and state displayed; private if sensitive | RP-F-012, RP-F-013, RP-F-014, RP-F-015, RP-F-016 |
| RP-OUT-004 | RP-P-04 | Review decision, publish status, current version and source hash | M21 approval and publication | authorized exact revision; filters and state displayed; private if sensitive | RP-F-017, RP-F-018, RP-F-019, RP-F-020 |
| RP-OUT-005 | RP-P-05 | Prior/new result linkage, revision reason, affected document/promotion references | M21 revision service | authorized exact revision; filters and state displayed; private if sensitive | RP-F-021, RP-F-022, RP-F-023, RP-F-024, RP-F-025 |

## Output behavior

- Counts use authorized source rows, explicit denominator and snapshot time; zero vs empty/unavailable distinguished.
- Exports inherit filters and exact revision; spreadsheet cells escaped against formula injection; files private, checksum/expiry/retention policy at 00.06/00.07.
- Pending artifacts display not ready; no synthetic rows or cross-tenant data.

## Traceability
| Function | Output ID |
| --- | --- |
| RP-F-001 | RP-OUT-001 |
| RP-F-002 | RP-OUT-001 |
| RP-F-003 | RP-OUT-001 |
| RP-F-004 | RP-OUT-001 |
| RP-F-005 | RP-OUT-002 |
| RP-F-006 | RP-OUT-002 |
| RP-F-007 | RP-OUT-002 |
| RP-F-008 | RP-OUT-002 |
| RP-F-009 | RP-OUT-002 |
| RP-F-010 | RP-OUT-002 |
| RP-F-011 | RP-OUT-002 |
| RP-F-012 | RP-OUT-003 |
| RP-F-013 | RP-OUT-003 |
| RP-F-014 | RP-OUT-003 |
| RP-F-015 | RP-OUT-003 |
| RP-F-016 | RP-OUT-003 |
| RP-F-017 | RP-OUT-004 |
| RP-F-018 | RP-OUT-004 |
| RP-F-019 | RP-OUT-004 |
| RP-F-020 | RP-OUT-004 |
| RP-F-021 | RP-OUT-005 |
| RP-F-022 | RP-OUT-005 |
| RP-F-023 | RP-OUT-005 |
| RP-F-024 | RP-OUT-005 |
| RP-F-025 | RP-OUT-005 |

## R2 action outputs (new IDs, original group IDs retained)

| Output ID | Function | Group | Payload or receipt | Access |
| --- | --- | --- | --- | --- |
| RP-AO-001 | RP-F-001 | RP-OUT-001 | Approved marks hash and matching candidate scope | M21 result processing; exact action permission and source revision |
| RP-AO-002 | RP-F-002 | RP-OUT-001 | Pinned grading/rule profile and validation issues | M21 result processing; exact action permission and source revision |
| RP-AO-003 | RP-F-003 | RP-OUT-001 | Ready/not ready with required missing components | M21 result processing; exact action permission and source revision |
| RP-AO-004 | RP-F-004 | RP-OUT-001 | Preview fingerprint and eligible/excluded counts | M21 result processing; exact action permission and source revision |
| RP-AO-005 | RP-F-005 | RP-OUT-002 | Subject obtained/full marks and unrounded percentage | M21 calculation; exact action permission and source revision |
| RP-AO-006 | RP-F-006 | RP-OUT-002 | Component pass outcomes and failure reasons | M21 calculation; exact action permission and source revision |
| RP-AO-007 | RP-F-007 | RP-OUT-002 | Optional subject treatment per rule snapshot | M21 calculation; exact action permission and source revision |
| RP-AO-008 | RP-F-008 | RP-OUT-002 | Weighted contribution by configured assessment | M21 calculation; exact action permission and source revision |
| RP-AO-009 | RP-F-009 | RP-OUT-002 | Overall GPA/status and rule version | M21 calculation; exact action permission and source revision |
| RP-AO-010 | RP-F-010 | RP-OUT-002 | Missing/absent/withheld classification and blockers | M21 calculation; exact action permission and source revision |
| RP-AO-011 | RP-F-011 | RP-OUT-002 | Calculation issues with source references | M21 calculation; exact action permission and source revision |
| RP-AO-012 | RP-F-012 | RP-OUT-003 | Individual subject results and total/GPA/status | M21 reporting; exact action permission and source revision |
| RP-AO-013 | RP-F-013 | RP-OUT-003 | Class tabulation with candidate rows | M21 reporting; exact action permission and source revision |
| RP-AO-014 | RP-F-014 | RP-OUT-003 | Grade/GPA distribution with denominator/exclusions | M21 reporting; exact action permission and source revision |
| RP-AO-015 | RP-F-015 | RP-OUT-003 | Rank or disabled reason; tie policy version | M21 reporting; exact action permission and source revision |
| RP-AO-016 | RP-F-016 | RP-OUT-003 | Private tabulation artifact and filters | M21 reporting; exact action permission and source revision |
| RP-AO-017 | RP-F-017 | RP-OUT-004 | Submitted result batch and frozen source hash | M21 approval and publication; exact action permission and source revision |
| RP-AO-018 | RP-F-018 | RP-OUT-004 | Approval decision and batch revision | M21 approval and publication; exact action permission and source revision |
| RP-AO-019 | RP-F-019 | RP-OUT-004 | Published version IDs and effective publication receipt | M21 approval and publication; exact action permission and source revision |
| RP-AO-020 | RP-F-020 | RP-OUT-004 | Publication and revision state | M21 approval and publication; exact action permission and source revision |
| RP-AO-021 | RP-F-021 | RP-OUT-005 | Affected result and document/promotion dependencies | M21 revision service; exact action permission and source revision |
| RP-AO-022 | RP-F-022 | RP-OUT-005 | Revision request and reason | M21 revision service; exact action permission and source revision |
| RP-AO-023 | RP-F-023 | RP-OUT-005 | New draft result version and fresh calculation issues | M21 revision service; exact action permission and source revision |
| RP-AO-024 | RP-F-024 | RP-OUT-005 | Approved supersession and atomic current pointer | M21 revision service; exact action permission and source revision |
| RP-AO-025 | RP-F-025 | RP-OUT-005 | Authorized exact version; not found/denied otherwise | M21 revision service; exact action permission and source revision |
