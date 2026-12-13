# M16-01 — Function List | Printable ID Card Generator

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE / STEP 00.04, not approved and not pushed. Source: [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_AI_Master_Prompt.txt), [M06 baseline](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md), [M14–M19 batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md), pinned HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. Original source/CSS/logo protected; proposed identifiers and page structures only. No coding, routes, migrations, runtime tests or feature expansion. Final acceptance is batch-level.

**Scope / ownership:** Owner-approved printable replacement only. RFID/device/scan/attendance excluded. M16 owns approved layout and issued artifact; M06 and M07/M08/M09 own holder identity. No payment or physical access control.

**Dependencies:** M04,M05,M06,M07,M08,M09; M01/M02 branding/media read where approved.

**Master database baseline (logical; not migration):** id_card_templates, issued_id_cards; shared media and audit.

Each action uses M05 current actor/action/object scope; the action names below are proposed logical names, not granted permissions. Mutation requests require authoritative state, expected revision and operation receipt where applicable; default deny. Examples below are planned acceptance fixtures, not test results.

| Function ID | Page ID | Function | Logical action | Input / context | Output | Enforcement | Acceptance fixture |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ID-F-001 | ID-P-01 | List templates | read | holder type; state; search | template list | M05 scoped access | Unauthorized layout not listed |
| ID-F-002 | ID-P-01 | Create template draft | create | name; holder type; proposed layout | draft template ID/version | Allowed types student/staff; no device fields | RFID input rejected as out of scope |
| ID-F-003 | ID-P-01 | Clone template version | clone | source template; new version | new draft and provenance | Approved layout immutable | Original issued card still references old template |
| ID-F-004 | ID-P-01 | Archive template | archive | template; reason; revision | archived template | No new use, existing issued records retained | Existing card can still be reprinted |
| ID-F-005 | ID-P-02 | Configure layout | edit | dimensions; allowed placeholder set; layout JSON | validated draft layout | Physical sizes/print rules proposed; no arbitrary HTML/script | Unsafe template content rejected |
| ID-F-006 | ID-P-02 | Resolve school branding | read | school context; approved logo/profile refs | safe branding projection | M04 authoritative, original logo protected | Missing logo shown as readiness issue if required |
| ID-F-007 | ID-P-02 | Preview safe sample | preview | draft template; synthetic sample | preview artifact | No real PII in sample defaults | Sample marked as preview, not issued |
| ID-F-008 | ID-P-02 | Preview authorized holder | preview | template; holder ref; permission scope | scoped populated preview | Minimum approved fields only; no NID/salary/guardian secrets | Cross-school holder denied |
| ID-F-009 | ID-P-03 | Submit template review | submit | template revision and layout fingerprint | review record | Validate layout schema and print bounds; no auto approval | Invalid field placeholder blocks submit |
| ID-F-010 | ID-P-03 | Review template | review | revision; decision; reason | approval or return | M05 authorized reviewer; exact immutable approved version | Edit after submit invalidates review |
| ID-F-011 | ID-P-04 | Search students | read | year/class/section; student query | authorized student IDs/labels | M06 authoritative identity and effective enrollment | Other class unauthorized record absent |
| ID-F-012 | ID-P-04 | Search staff | read | holder staff type; department/query | authorized staff IDs/labels | M07/M08/M09 effective designation; no duplicate staff master | Inactive or unverified holder flagged |
| ID-F-013 | ID-P-04 | Check issuance readiness | validate | holder; template; dates; fields | eligible or missing reasons | Exactly one holder; required photo policy unresolved until approved | Both student and staff ID rejected |
| ID-F-014 | ID-P-05 | Preview individual card | preview | holder; template; issue/expiry | preview not issued | Current fields resolved from sources; no document number allocation on preview | Preview repeated does not create issue row |
| ID-F-015 | ID-P-05 | Issue individual card | issue | holder; approved template; dates; operation ID | issued record and snapshot | Unique document no; dates valid; atomic idempotency | Same operation returns same document no |
| ID-F-016 | ID-P-05 | Render issued PDF | render | issued ID; pinned layout/snapshot | private PDF artifact | Never re-read current identity for historical render | Changed student name does not alter issued content |
| ID-F-017 | ID-P-05 | Download/print card | export | issued ID; authorization | private printable output | Scope enforced at each access; no public raw file URL | Unauthorized download denied |
| ID-F-018 | ID-P-06 | Preview bulk selection | preview_bulk | template; holder IDs; dates | deduplicated eligible list; issues | Exact selection + revision fingerprint; no silent skip | Duplicate holder identified |
| ID-F-019 | ID-P-06 | Confirm bulk issue | issue_bulk | preview fingerprint; operation ID | batch outcomes | Recheck all holders; atomicity/partial policy to approve before implementation | Stale eligibility prevents unsafe issuance |
| ID-F-020 | ID-P-06 | Inspect issuance outcomes | read | operation/receipt ID | issued refs and error reasons | Only authorized results; retry without duplicates | Failed render not misreported as successful print |
| ID-F-021 | ID-P-07 | View issued history | read_history | holder; document no; date | historical snapshot and issue status | No editing snapshot or document no | Old class/designation preserved |
| ID-F-022 | ID-P-07 | Reprint issued card | reprint | issued ID; reason if policy | same pinned artifact; audit | No new identity data or new doc no | Profile update does not alter reprint |
| ID-F-023 | ID-P-07 | Controlled replacement | replace | original card; reason; approved template; dates | new issuance + history link proposal | Original immutable; exact replacement state policy pending | Old record remains readable; no overwritten snapshot |

Total: 23 function IDs. Detailed Field IDs, output IDs, formal business rules, integration contracts, database mappings and wireframes are linked in Steps 04–10; not approved until batch acceptance.
