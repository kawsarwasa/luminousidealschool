# M16-05 — Output Specification | Printable ID Card Generator

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Output register
Every output is scoped to actor and exact source/version. Server generates derived values; unknown differs from zero. Read views must not allocate records. Exports check current permission, approved state, version and private artifact scope.

| Output ID | Function | Page | Result/columns | Source and enforcement |
| --- | --- | --- | --- | --- |
| ID-OUT-001 | ID-F-001 | ID-P-01 | template list | M05 scoped access |
| ID-OUT-002 | ID-F-002 | ID-P-01 | draft template ID/version | Allowed types student/staff; no device fields |
| ID-OUT-003 | ID-F-003 | ID-P-01 | new draft and provenance | Approved layout immutable |
| ID-OUT-004 | ID-F-004 | ID-P-01 | archived template | No new use, existing issued records retained |
| ID-OUT-005 | ID-F-005 | ID-P-02 | validated draft layout | Physical sizes/print rules proposed; no arbitrary HTML/script |
| ID-OUT-006 | ID-F-006 | ID-P-02 | safe branding projection | M04 authoritative, original logo protected |
| ID-OUT-007 | ID-F-007 | ID-P-02 | preview artifact | No real PII in sample defaults |
| ID-OUT-008 | ID-F-008 | ID-P-02 | scoped populated preview | Minimum approved fields only; no NID/salary/guardian secrets |
| ID-OUT-009 | ID-F-009 | ID-P-03 | review record | Validate layout schema and print bounds; no auto approval |
| ID-OUT-010 | ID-F-010 | ID-P-03 | approval or return | M05 authorized reviewer; exact immutable approved version |
| ID-OUT-011 | ID-F-011 | ID-P-04 | authorized student IDs/labels | M06 authoritative identity and effective enrollment |
| ID-OUT-012 | ID-F-012 | ID-P-04 | authorized staff IDs/labels | M07/M08/M09 effective designation; no duplicate staff master |
| ID-OUT-013 | ID-F-013 | ID-P-04 | eligible or missing reasons | Exactly one holder; required photo policy unresolved until approved |
| ID-OUT-014 | ID-F-014 | ID-P-05 | preview not issued | Current fields resolved from sources; no document number allocation on preview |
| ID-OUT-015 | ID-F-015 | ID-P-05 | issued record and snapshot | Unique document no; dates valid; atomic idempotency |
| ID-OUT-016 | ID-F-016 | ID-P-05 | private PDF artifact | Never re-read current identity for historical render |
| ID-OUT-017 | ID-F-017 | ID-P-05 | private printable output | Scope enforced at each access; no public raw file URL |
| ID-OUT-018 | ID-F-018 | ID-P-06 | deduplicated eligible list; issues | Exact selection + revision fingerprint; no silent skip |
| ID-OUT-019 | ID-F-019 | ID-P-06 | batch outcomes | Recheck all holders; atomicity/partial policy to approve before implementation |
| ID-OUT-020 | ID-F-020 | ID-P-06 | issued refs and error reasons | Only authorized results; retry without duplicates |
| ID-OUT-021 | ID-F-021 | ID-P-07 | historical snapshot and issue status | No editing snapshot or document no |
| ID-OUT-022 | ID-F-022 | ID-P-07 | same pinned artifact; audit | No new identity data or new doc no |
| ID-OUT-023 | ID-F-023 | ID-P-07 | new issuance + history link proposal | Original immutable; exact replacement state policy pending |

## Page/report layout
| Page | Primary view | Filters | Actions |
| --- | --- | --- | --- |
| ID-P-01 | Template registry, version | Holder type, state, version | Create, edit, clone, archive |
| ID-P-02 | Preview using safe sample or scoped holder | Draft template, holder type, layout | Configure allowed placeholders and print layout |
| ID-P-03 | Approval and immutable version | Template version, state, revision | Submit, return, approve |
| ID-P-04 | Authorized holder selection, missing fields | Holder type, year/class or staff scope, eligibility | Search, select, verify |
| ID-P-05 | Immutable issued snapshot and PDF | Holder, approved template, issue/expiry date | Preview, issue, print |
| ID-P-06 | Eligible set and per-holder outcome | Approved template, selected holders, dates | Preview, confirm, inspect results |
| ID-P-07 | Original snapshot and artifact/history | Holder, document no, issue status/date | Read, reprint, controlled replacement |

## Report contract
Header: school name, authorized filters, exact version/effective date, generated timestamp, status and source freshness. Stable sorting with unique ID tie-breaker. Proposed default page size 25 (10/25/50); exports use same filters, exact snapshot and separate permission. Do not represent unavailable results as empty or zero.
