> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M22-04 — Marksheet Generator: Input Specification

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

R required; C conditional on selected action; O optional; A auto/read-only; combinations such as A/C require owner validation. UUID values are references, not free text. No defaults assumed except Master explicit defaults. Page-level candidate function mapping is deliberately broader than final per-control applicability.

| ID | Page | Field | Type | Applicability | Source/storage | Validation | Page function candidates |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MS-IN-001 | MS-P-01 | exam/class/section | FK context | R | M20/M06 source query | historical candidate scope | MS-F-001, MS-F-002, MS-F-003 |
| MS-IN-002 | MS-P-01 | result selection | multi UUID | R | marksheets.result_id | approved, not draft; exact version | MS-F-001, MS-F-002, MS-F-003 |
| MS-IN-003 | MS-P-01 | selection mode | enum | R | request only | individual or bulk selected | MS-F-001, MS-F-002, MS-F-003 |
| MS-IN-004 | MS-P-01 | Context filters: year / exam / class / section / result version | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | MS-F-001, MS-F-002, MS-F-003 |
| MS-IN-005 | MS-P-02 | template | UUID FK | R | marksheets.template_version_id | approved M04 marksheet type | MS-F-004, MS-F-005, MS-F-006, MS-F-007 |
| MS-IN-006 | MS-P-02 | language | text 10 | R | marksheets.language | enabled template language | MS-F-004, MS-F-005, MS-F-006, MS-F-007 |
| MS-IN-007 | MS-P-02 | issue date | date | R | marksheets.issue_date | server default only if authorized | MS-F-004, MS-F-005, MS-F-006, MS-F-007 |
| MS-IN-008 | MS-P-02 | signature | UUID FK | C | marksheet_snapshots.template_data | effective M04 signatory type/date | MS-F-004, MS-F-005, MS-F-006, MS-F-007 |
| MS-IN-009 | MS-P-02 | remarks | text | O | marksheet_snapshots.template_data (proposal) | permitted template safe text | MS-F-004, MS-F-005, MS-F-006, MS-F-007 |
| MS-IN-010 | MS-P-02 | Context filters: template version / language / issue date | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | MS-F-004, MS-F-005, MS-F-006, MS-F-007 |
| MS-IN-011 | MS-P-03 | preview fingerprint | opaque token | A | proposed issuance receipt; G05 | bind selection/template/source versions | MS-F-008, MS-F-009, MS-F-010, MS-F-011, MS-F-012 |
| MS-IN-012 | MS-P-03 | issue confirmation | command | R | M22 issue service | atomic selected issue | MS-F-008, MS-F-009, MS-F-010, MS-F-011, MS-F-012 |
| MS-IN-013 | MS-P-03 | number | text 40 | A | marksheets.document_no | unique school, immutable | MS-F-008, MS-F-009, MS-F-010, MS-F-011, MS-F-012 |
| MS-IN-014 | MS-P-03 | artifact | UUID FK | A | marksheet_artifacts.file_id | private PDF, checksum | MS-F-008, MS-F-009, MS-F-010, MS-F-011, MS-F-012 |
| MS-IN-015 | MS-P-03 | retry reference | UUID FK | C | marksheets.id | same issue; no new number | MS-F-008, MS-F-009, MS-F-010, MS-F-011, MS-F-012 |
| MS-IN-016 | MS-P-03 | Context filters: year / exam / class / batch | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | MS-F-008, MS-F-009, MS-F-010, MS-F-011, MS-F-012 |
| MS-IN-017 | MS-P-04 | issue reference | UUID FK | R | marksheets.id | authorized old issue | MS-F-013, MS-F-014, MS-F-015, MS-F-016 |
| MS-IN-018 | MS-P-04 | revision reason | text | C | M05 audit and proposed lineage G05 | required for reissue | MS-F-013, MS-F-014, MS-F-015, MS-F-016 |
| MS-IN-019 | MS-P-04 | replacement result | UUID FK | C | marksheets.result_id | new eligible approved version | MS-F-013, MS-F-014, MS-F-015, MS-F-016 |
| MS-IN-020 | MS-P-04 | status | enum | A | marksheets.status | explicit superseded/revoked lineage | MS-F-013, MS-F-014, MS-F-015, MS-F-016 |
| MS-IN-021 | MS-P-04 | Context filters: year / exam / class / document number / status | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | MS-F-013, MS-F-014, MS-F-015, MS-F-016 |

## Dialog placement
| Dialog | Page | Function | Purpose | Candidate controls | Behavior |
| --- | --- | --- | --- | --- | --- |
| MS-DLG-001 | MS-P-03 | MS-F-008 | Issue individual marksheet | MS-IN-011, MS-IN-012, MS-IN-013, MS-IN-014, MS-IN-015, MS-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| MS-DLG-002 | MS-P-03 | MS-F-009 | Issue selected bulk | MS-IN-011, MS-IN-012, MS-IN-013, MS-IN-014, MS-IN-015, MS-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| MS-DLG-003 | MS-P-03 | MS-F-010 | Render PDF | MS-IN-011, MS-IN-012, MS-IN-013, MS-IN-014, MS-IN-015, MS-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| MS-DLG-004 | MS-P-03 | MS-F-011 | Retry failed artifact | MS-IN-011, MS-IN-012, MS-IN-013, MS-IN-014, MS-IN-015, MS-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| MS-DLG-005 | MS-P-03 | MS-F-012 | Print or download | MS-IN-011, MS-IN-012, MS-IN-013, MS-IN-014, MS-IN-015, MS-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| MS-DLG-006 | MS-P-04 | MS-F-014 | Request reissue | MS-IN-017, MS-IN-018, MS-IN-019, MS-IN-020, MS-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| MS-DLG-007 | MS-P-04 | MS-F-015 | Issue authorized new revision | MS-IN-017, MS-IN-018, MS-IN-019, MS-IN-020, MS-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| MS-DLG-008 | MS-P-04 | MS-F-016 | Serve portal download | MS-IN-017, MS-IN-018, MS-IN-019, MS-IN-020, MS-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

## R2 action-specific refinement — proposed

Existing R1 page candidates remain historical; this matrix narrows them by action. Selected record identity, school, actor, grant, applicable source revision and operation key are server context, not new user-entered fields. Auto/C fields are resolved or validated by owner; selection does not imply authorization. Exact physical request field names and permission IDs are not asserted approved. Controls may be inherited from a prior wizard step; issue/approval actions bind the prior validated selection fingerprint.

| Function | Page | Action | Input/control IDs | Server-derived IDs | Action output ID | Output / receipt | Existing output group | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| MS-F-001 | MS-P-01 | read_eligible | MS-IN-001, MS-IN-004 | — | MS-AO-001 | Eligible approved result list and source versions | MS-OUT-001 | M22 issue service |
| MS-F-002 | MS-P-01 | select_student | MS-IN-001, MS-IN-002, MS-IN-003 | — | MS-AO-002 | One selected eligible result | MS-OUT-001 | M22 issue service |
| MS-F-003 | MS-P-01 | select_bulk | MS-IN-001, MS-IN-002, MS-IN-003, MS-IN-004 | — | MS-AO-003 | Selected result IDs and ineligible exceptions | MS-OUT-001 | M22 issue service |
| MS-F-004 | MS-P-02 | select_template | MS-IN-005, MS-IN-006, MS-IN-007 | — | MS-AO-004 | Template version, language and effective issue date | MS-OUT-002 | M22 preview with M04 |
| MS-F-005 | MS-P-02 | select_signature | MS-IN-007, MS-IN-008 | — | MS-AO-005 | Authorized signatory reference or missing authority | MS-OUT-002 | M22 preview with M04 |
| MS-F-006 | MS-P-02 | preview | MS-IN-005, MS-IN-006, MS-IN-007, MS-IN-008, MS-IN-009 | — | MS-AO-006 | Preview fields and fingerprint; no issue number | MS-OUT-002 | M22 preview with M04 |
| MS-F-007 | MS-P-02 | validate | MS-IN-005, MS-IN-006, MS-IN-007, MS-IN-008, MS-IN-009 | — | MS-AO-007 | Ready/not ready and missing snapshot fields | MS-OUT-002 | M22 preview with M04 |
| MS-F-008 | MS-P-03 | issue | MS-IN-012 | MS-IN-011 | MS-AO-008 | Single issue record, number, render pending state | MS-OUT-003 | M22 issue service |
| MS-F-009 | MS-P-03 | bulk_issue | MS-IN-012 | MS-IN-011 | MS-AO-009 | Atomic selected issue IDs and render statuses | MS-OUT-003 | M22 issue service |
| MS-F-010 | MS-P-03 | render | None; server context | MS-IN-013, MS-IN-014 | MS-AO-010 | Private artifact checksum or render error | MS-OUT-003 | M22 issue service |
| MS-F-011 | MS-P-03 | retry_render | MS-IN-015 | MS-IN-013, MS-IN-014 | MS-AO-011 | Same issue and artifact retry outcome | MS-OUT-003 | M22 issue service |
| MS-F-012 | MS-P-03 | download | None; server context | MS-IN-013, MS-IN-014 | MS-AO-012 | Authorized artifact bytes/print status | MS-OUT-003 | M22 issue service |
| MS-F-013 | MS-P-04 | read_history | MS-IN-017, MS-IN-021 | MS-IN-020 | MS-AO-013 | Issue history with superseded state | MS-OUT-004 | M22 revision service |
| MS-F-014 | MS-P-04 | request_revision | MS-IN-017, MS-IN-018, MS-IN-019 | — | MS-AO-014 | Reissue request and dependency impact | MS-OUT-004 | M22 revision service |
| MS-F-015 | MS-P-04 | revise | MS-IN-017, MS-IN-018, MS-IN-019 | — | MS-AO-015 | New issue number, old lineage retained | MS-OUT-004 | M22 revision service |
| MS-F-016 | MS-P-04 | portal_download | MS-IN-017 | MS-IN-020 | MS-AO-016 | Own published current permitted PDF or denial | MS-OUT-004 | M22 revision service |
