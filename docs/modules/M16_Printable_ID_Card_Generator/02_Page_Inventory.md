# M16-02 — Page Inventory | Printable ID Card Generator

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE / STEP 00.04, not approved and not pushed. Source: [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_AI_Master_Prompt.txt), [M06 baseline](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md), [M14–M19 batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md), pinned HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. Original source/CSS/logo protected; proposed identifiers and page structures only. No coding, routes, migrations, runtime tests or feature expansion. Final acceptance is batch-level.

**Scope / ownership:** Owner-approved printable replacement only. RFID/device/scan/attendance excluded. M16 owns approved layout and issued artifact; M06 and M07/M08/M09 own holder identity. No payment or physical access control.

**Dependencies:** M04,M05,M06,M07,M08,M09; M01/M02 branding/media read where approved.

**Master database baseline (logical; not migration):** id_card_templates, issued_id_cards; shared media and audit.

Logical page IDs are stable within this draft; actual route names and file ownership remain proposals until architecture reconciliation. One authorized page may host a drawer/modal; no new top-level module implied. Filters are permission-aware and only applicable to relevant sources.

| Page ID | Page | Context / filters | Action families | Primary output | Function IDs |
| --- | --- | --- | --- | --- | --- |
| ID-P-01 | ID card templates | Holder type, state, version | Create, edit, clone, archive | Template registry, version | ID-F-001, ID-F-002, ID-F-003, ID-F-004 |
| ID-P-02 | Template editor and preview | Draft template, holder type, layout | Configure allowed placeholders and print layout | Preview using safe sample or scoped holder | ID-F-005, ID-F-006, ID-F-007, ID-F-008 |
| ID-P-03 | Template review | Template version, state, revision | Submit, return, approve | Approval and immutable version | ID-F-009, ID-F-010 |
| ID-P-04 | Holder selection and readiness | Holder type, year/class or staff scope, eligibility | Search, select, verify | Authorized holder selection, missing fields | ID-F-011, ID-F-012, ID-F-013 |
| ID-P-05 | Individual issuance | Holder, approved template, issue/expiry date | Preview, issue, print | Immutable issued snapshot and PDF | ID-F-014, ID-F-015, ID-F-016, ID-F-017 |
| ID-P-06 | Bulk issuance | Approved template, selected holders, dates | Preview, confirm, inspect results | Eligible set and per-holder outcome | ID-F-018, ID-F-019, ID-F-020 |
| ID-P-07 | Issued card history | Holder, document no, issue status/date | Read, reprint, controlled replacement | Original snapshot and artifact/history | ID-F-021, ID-F-022, ID-F-023 |

Total: 7 pages, 23 functions mapped. Empty, denied, stale, source-unavailable and error states are distinct. Sensitive content never appears in public lists, error details or cached cross-user projections.
