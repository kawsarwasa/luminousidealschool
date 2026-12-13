# M16-03 — Page Structure & Filter Applicability | Printable ID Card Generator

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE / STEP 00.04, not approved and not pushed. Source: [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_AI_Master_Prompt.txt), [M06 baseline](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md), [M14–M19 batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md), pinned HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. Original source/CSS/logo protected; proposed identifiers and page structures only. No coding, routes, migrations, runtime tests or feature expansion. Final acceptance is batch-level.

**Scope / ownership:** Owner-approved printable replacement only. RFID/device/scan/attendance excluded. M16 owns approved layout and issued artifact; M06 and M07/M08/M09 own holder identity. No payment or physical access control.

**Dependencies:** M04,M05,M06,M07,M08,M09; M01/M02 branding/media read where approved.

**Master database baseline (logical; not migration):** id_card_templates, issued_id_cards; shared media and audit.

Proposed layout: preserve original dashboard shell, topbar, sidebar, red/gold/blue palette, CSS cascade, mobile drawer and original logo. No redesign. Per-page filter applicability below is restricted to authorized data. Context changes revalidate dependent filters; no unauthorized totals. Exact field widgets, dialogs, outputs and component IDs are specified in Steps 04–09.

## ID-P-01 — ID card templates

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| ID-P-01-S01 | Context and breadcrumb | Holder type, state, version |
| ID-P-01-S02 | Authorized action bar | Create, edit, clone, archive |
| ID-P-01-S03 | Primary work area | Template registry, version |
| ID-P-01-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| ID-F-001 | read | holder type; state; search | M05 scoped access |
| ID-F-002 | create | name; holder type; proposed layout | Allowed types student/staff; no device fields |
| ID-F-003 | clone | source template; new version | Approved layout immutable |
| ID-F-004 | archive | template; reason; revision | No new use, existing issued records retained |


## ID-P-02 — Template editor and preview

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| ID-P-02-S01 | Context and breadcrumb | Draft template, holder type, layout |
| ID-P-02-S02 | Authorized action bar | Configure allowed placeholders and print layout |
| ID-P-02-S03 | Primary work area | Preview using safe sample or scoped holder |
| ID-P-02-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| ID-F-005 | edit | dimensions; allowed placeholder set; layout JSON | Physical sizes/print rules proposed; no arbitrary HTML/script |
| ID-F-006 | read | school context; approved logo/profile refs | M04 authoritative, original logo protected |
| ID-F-007 | preview | draft template; synthetic sample | No real PII in sample defaults |
| ID-F-008 | preview | template; holder ref; permission scope | Minimum approved fields only; no NID/salary/guardian secrets |


## ID-P-03 — Template review

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| ID-P-03-S01 | Context and breadcrumb | Template version, state, revision |
| ID-P-03-S02 | Authorized action bar | Submit, return, approve |
| ID-P-03-S03 | Primary work area | Approval and immutable version |
| ID-P-03-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| ID-F-009 | submit | template revision and layout fingerprint | Validate layout schema and print bounds; no auto approval |
| ID-F-010 | review | revision; decision; reason | M05 authorized reviewer; exact immutable approved version |


## ID-P-04 — Holder selection and readiness

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| ID-P-04-S01 | Context and breadcrumb | Holder type, year/class or staff scope, eligibility |
| ID-P-04-S02 | Authorized action bar | Search, select, verify |
| ID-P-04-S03 | Primary work area | Authorized holder selection, missing fields |
| ID-P-04-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| ID-F-011 | read | year/class/section; student query | M06 authoritative identity and effective enrollment |
| ID-F-012 | read | holder staff type; department/query | M07/M08/M09 effective designation; no duplicate staff master |
| ID-F-013 | validate | holder; template; dates; fields | Exactly one holder; required photo policy unresolved until approved |


## ID-P-05 — Individual issuance

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| ID-P-05-S01 | Context and breadcrumb | Holder, approved template, issue/expiry date |
| ID-P-05-S02 | Authorized action bar | Preview, issue, print |
| ID-P-05-S03 | Primary work area | Immutable issued snapshot and PDF |
| ID-P-05-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| ID-F-014 | preview | holder; template; issue/expiry | Current fields resolved from sources; no document number allocation on preview |
| ID-F-015 | issue | holder; approved template; dates; operation ID | Unique document no; dates valid; atomic idempotency |
| ID-F-016 | render | issued ID; pinned layout/snapshot | Never re-read current identity for historical render |
| ID-F-017 | export | issued ID; authorization | Scope enforced at each access; no public raw file URL |


## ID-P-06 — Bulk issuance

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| ID-P-06-S01 | Context and breadcrumb | Approved template, selected holders, dates |
| ID-P-06-S02 | Authorized action bar | Preview, confirm, inspect results |
| ID-P-06-S03 | Primary work area | Eligible set and per-holder outcome |
| ID-P-06-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| ID-F-018 | preview_bulk | template; holder IDs; dates | Exact selection + revision fingerprint; no silent skip |
| ID-F-019 | issue_bulk | preview fingerprint; operation ID | Recheck all holders; atomicity/partial policy to approve before implementation |
| ID-F-020 | read | operation/receipt ID | Only authorized results; retry without duplicates |


## ID-P-07 — Issued card history

| Section ID | Purpose | Content / control |
| --- | --- | --- |
| ID-P-07-S01 | Context and breadcrumb | Holder, document no, issue status/date |
| ID-P-07-S02 | Authorized action bar | Read, reprint, controlled replacement |
| ID-P-07-S03 | Primary work area | Original snapshot and artifact/history |
| ID-P-07-S04 | Validation / state / audit | Permission denial, empty, loading, stale revision, validation and source unavailable; relevant action receipt or revision |

| Function ID | Action | Placement / input context | Success and error condition |
| --- | --- | --- | --- |
| ID-F-021 | read_history | holder; document no; date | No editing snapshot or document no |
| ID-F-022 | reprint | issued ID; reason if policy | No new identity data or new doc no |
| ID-F-023 | replace | original card; reason; approved template; dates | Original immutable; exact replacement state policy pending |

