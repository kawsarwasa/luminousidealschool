> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M23-04 — Admit Card Generator: Input Specification

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

R required; C conditional on selected action; O optional; A auto/read-only; combinations such as A/C require owner validation. UUID values are references, not free text. No defaults assumed except Master explicit defaults. Page-level candidate function mapping is deliberately broader than final per-control applicability.

| ID | Page | Field | Type | Applicability | Source/storage | Validation | Page function candidates |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AD-IN-001 | AD-P-01 | exam/class/section | FK context | R | M20/M06 source query | historical candidate scope | AD-F-001, AD-F-002, AD-F-003 |
| AD-IN-002 | AD-P-01 | candidates | multi UUID | R | admit_cards.candidate_id | eligible exact exam roster | AD-F-001, AD-F-002, AD-F-003 |
| AD-IN-003 | AD-P-01 | schedule revision | opaque token | A | admit_card_snapshots.schedule_data | published exact schedule, G01 | AD-F-001, AD-F-002, AD-F-003 |
| AD-IN-004 | AD-P-01 | Context filters: year / exam / class / section / eligibility | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | AD-F-001, AD-F-002, AD-F-003 |
| AD-IN-005 | AD-P-02 | template | UUID FK | R | admit_cards.template_version_id | approved M04 admit type | AD-F-004, AD-F-005, AD-F-006, AD-F-007, AD-F-008 |
| AD-IN-006 | AD-P-02 | language | text 10 | R | admit_cards.language | enabled language | AD-F-004, AD-F-005, AD-F-006, AD-F-007, AD-F-008 |
| AD-IN-007 | AD-P-02 | issue date | date | R | admit_cards.issue_date | authorized date | AD-F-004, AD-F-005, AD-F-006, AD-F-007, AD-F-008 |
| AD-IN-008 | AD-P-02 | signature | UUID FK | C | admit_card_snapshots.template_data | effective authorized M04 signatory | AD-F-004, AD-F-005, AD-F-006, AD-F-007, AD-F-008 |
| AD-IN-009 | AD-P-02 | instructions | text | O | admit_card_snapshots.template_data | safe text | AD-F-004, AD-F-005, AD-F-006, AD-F-007, AD-F-008 |
| AD-IN-010 | AD-P-02 | include schedule | boolean | O | admit_card_snapshots.template_data | omit only approved layout; underlying published schedule pinned | AD-F-004, AD-F-005, AD-F-006, AD-F-007, AD-F-008 |
| AD-IN-011 | AD-P-02 | Context filters: template version / language / issue date | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | AD-F-004, AD-F-005, AD-F-006, AD-F-007, AD-F-008 |
| AD-IN-012 | AD-P-03 | issue confirmation | command | R | M23 service | validate all selected and preview fingerprint | AD-F-009, AD-F-010, AD-F-011, AD-F-012 |
| AD-IN-013 | AD-P-03 | number | text 40 | A | admit_cards.document_no | unique school | AD-F-009, AD-F-010, AD-F-011, AD-F-012 |
| AD-IN-014 | AD-P-03 | artifact | UUID FK | A | admit_card_artifacts.file_id | private PDF | AD-F-009, AD-F-010, AD-F-011, AD-F-012 |
| AD-IN-015 | AD-P-03 | retry reference | UUID FK | C | admit_cards.id | same issue number | AD-F-009, AD-F-010, AD-F-011, AD-F-012 |
| AD-IN-016 | AD-P-03 | Context filters: year / exam / class / batch | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | AD-F-009, AD-F-010, AD-F-011, AD-F-012 |
| AD-IN-017 | AD-P-04 | prior card | UUID FK | R | admit_cards.id | authorized historical issue | AD-F-013, AD-F-014, AD-F-015, AD-F-016, AD-F-017 |
| AD-IN-018 | AD-P-04 | revision reason | text | C | M05 audit; proposed lineage G05 | required on reissue/revoke | AD-F-013, AD-F-014, AD-F-015, AD-F-016, AD-F-017 |
| AD-IN-019 | AD-P-04 | new schedule revision | opaque token | A | admit_card_snapshots.schedule_data | published current version | AD-F-013, AD-F-014, AD-F-015, AD-F-016, AD-F-017 |
| AD-IN-020 | AD-P-04 | status | enum | A | admit_cards.status | issued/superseded/revoked per approved transitions | AD-F-013, AD-F-014, AD-F-015, AD-F-016, AD-F-017 |
| AD-IN-021 | AD-P-04 | Context filters: year / exam / document number / status | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | AD-F-013, AD-F-014, AD-F-015, AD-F-016, AD-F-017 |

## Dialog placement
| Dialog | Page | Function | Purpose | Candidate controls | Behavior |
| --- | --- | --- | --- | --- | --- |
| AD-DLG-001 | AD-P-02 | AD-F-006 | Set instructions and schedule inclusion | AD-IN-005, AD-IN-006, AD-IN-007, AD-IN-008, AD-IN-009, AD-IN-010, AD-IN-011 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| AD-DLG-002 | AD-P-03 | AD-F-009 | Issue individual card | AD-IN-012, AD-IN-013, AD-IN-014, AD-IN-015, AD-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| AD-DLG-003 | AD-P-03 | AD-F-010 | Issue bulk cards | AD-IN-012, AD-IN-013, AD-IN-014, AD-IN-015, AD-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| AD-DLG-004 | AD-P-03 | AD-F-011 | Render and retry PDF | AD-IN-012, AD-IN-013, AD-IN-014, AD-IN-015, AD-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| AD-DLG-005 | AD-P-03 | AD-F-012 | Download or print | AD-IN-012, AD-IN-013, AD-IN-014, AD-IN-015, AD-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| AD-DLG-006 | AD-P-04 | AD-F-015 | Request authorized reissue | AD-IN-017, AD-IN-018, AD-IN-019, AD-IN-020, AD-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| AD-DLG-007 | AD-P-04 | AD-F-016 | Supersede or revoke previous card | AD-IN-017, AD-IN-018, AD-IN-019, AD-IN-020, AD-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| AD-DLG-008 | AD-P-04 | AD-F-017 | Serve student portal | AD-IN-017, AD-IN-018, AD-IN-019, AD-IN-020, AD-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

## R2 action-specific refinement — proposed

Existing R1 page candidates remain historical; this matrix narrows them by action. Selected record identity, school, actor, grant, applicable source revision and operation key are server context, not new user-entered fields. Auto/C fields are resolved or validated by owner; selection does not imply authorization. Exact physical request field names and permission IDs are not asserted approved. Controls may be inherited from a prior wizard step; issue/approval actions bind the prior validated selection fingerprint.

| Function | Page | Action | Input/control IDs | Server-derived IDs | Action output ID | Output / receipt | Existing output group | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AD-F-001 | AD-P-01 | read_eligible | AD-IN-001, AD-IN-004 | — | AD-AO-001 | Eligible candidate rows and published schedule revision | AD-OUT-001 | M23 issue service |
| AD-F-002 | AD-P-01 | select_candidate | AD-IN-001, AD-IN-002 | AD-IN-003 | AD-AO-002 | One selected candidate and current schedule | AD-OUT-001 | M23 issue service |
| AD-F-003 | AD-P-01 | select_bulk | AD-IN-001, AD-IN-002, AD-IN-004 | AD-IN-003 | AD-AO-003 | Selected eligible candidates, exclusion reasons | AD-OUT-001 | M23 issue service |
| AD-F-004 | AD-P-02 | select_template | AD-IN-005, AD-IN-006, AD-IN-007 | — | AD-AO-004 | Approved template and issue date | AD-OUT-002 | M23 preview with M04 |
| AD-F-005 | AD-P-02 | select_signatory | AD-IN-007, AD-IN-008 | — | AD-AO-005 | Authorized signatory reference | AD-OUT-002 | M23 preview with M04 |
| AD-F-006 | AD-P-02 | configure | AD-IN-009, AD-IN-010 | — | AD-AO-006 | Instructions and schedule-display setting | AD-OUT-002 | M23 preview with M04 |
| AD-F-007 | AD-P-02 | preview | AD-IN-005, AD-IN-006, AD-IN-007, AD-IN-008, AD-IN-009, AD-IN-010 | — | AD-AO-007 | Preview pinned candidate/schedule/branding; no number | AD-OUT-002 | M23 preview with M04 |
| AD-F-008 | AD-P-02 | validate | AD-IN-005, AD-IN-006, AD-IN-007, AD-IN-008, AD-IN-009, AD-IN-010 | — | AD-AO-008 | Readiness and stale/missing context warnings | AD-OUT-002 | M23 preview with M04 |
| AD-F-009 | AD-P-03 | issue | AD-IN-012 | — | AD-AO-009 | Single issue record, document number, render state | AD-OUT-003 | M23 issue service |
| AD-F-010 | AD-P-03 | bulk_issue | AD-IN-012 | — | AD-AO-010 | Atomic selected card records and render states | AD-OUT-003 | M23 issue service |
| AD-F-011 | AD-P-03 | render | AD-IN-015 | AD-IN-013, AD-IN-014 | AD-AO-011 | PDF checksum/ready state or retryable failure | AD-OUT-003 | M23 issue service |
| AD-F-012 | AD-P-03 | download | None; server context | AD-IN-013, AD-IN-014 | AD-AO-012 | Authorized print/download artifact | AD-OUT-003 | M23 issue service |
| AD-F-013 | AD-P-04 | read_history | AD-IN-017, AD-IN-021 | AD-IN-020 | AD-AO-013 | Issue register, current/stale/revoked status | AD-OUT-004 | M23 revision service |
| AD-F-014 | AD-P-04 | inspect_impact | AD-IN-017 | AD-IN-019 | AD-AO-014 | Affected card references after schedule change | AD-OUT-004 | M23 revision service |
| AD-F-015 | AD-P-04 | request_revision | AD-IN-017, AD-IN-018 | AD-IN-019 | AD-AO-015 | Authorized reissue request and reason | AD-OUT-004 | M23 revision service |
| AD-F-016 | AD-P-04 | revise | AD-IN-017, AD-IN-018 | AD-IN-019 | AD-AO-016 | Replacement issue and prior superseded/revoked status | AD-OUT-004 | M23 revision service |
| AD-F-017 | AD-P-04 | portal_download | AD-IN-017 | AD-IN-020 | AD-AO-017 | Own current eligible card artifact or denial | AD-OUT-004 | M23 revision service |
