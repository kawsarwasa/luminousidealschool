# M16-04 — Input Specification | Printable ID Card Generator

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Input register
R required; O optional; C conditional; A automatic read-only. No implicit default except explicitly stated. IDs identify controls, not permission grants. FK selects must use M05 scoped query and server validation; all text is safely encoded. Action mapping identifies registered fields; extra action context such as selected record ID, filter state, review ID and fingerprint remains explicitly listed in Step01/04. Context controls apply when required, not universally mandatory.

| Field ID | Page | Field | Storage/authority | Req | Validation / source |
| --- | --- | --- | --- | --- | --- |
| ID-IN-001 | ID-P-01 | template name | id_card_templates.name | R | Nonblank <=120; school-scoped |
| ID-IN-002 | ID-P-01 | holder type | id_card_templates.holder_type | R | student/staff only |
| ID-IN-003 | ID-P-01 | source template | id_card_templates.id | C | Exact version; authorized clone |
| ID-IN-004 | ID-P-02 | dimensions and orientation | id_card_templates.layout_json | R | Proposed CR80 85.60×53.98 mm; safe bounds |
| ID-IN-005 | ID-P-02 | placeholder set | id_card_templates.layout_json | R | Allowlisted minimum fields; no sensitive fields |
| ID-IN-006 | ID-P-02 | layout coordinates and styles | id_card_templates.layout_json | R | Typed bounded JSON, no executable code |
| ID-IN-007 | ID-P-02 | school logo and branding | M04 read / issued snapshot | A | Authorized pinned media; original design preserved |
| ID-IN-008 | ID-P-02 | preview sample/holder | query only | C | Synthetic or exact authorized holder; no persistence |
| ID-IN-009 | ID-P-03 | review decision | shared approval record (mapping gap) | R | Approve/return; exact layout fingerprint |
| ID-IN-010 | ID-P-04 | student reference | issued_id_cards.student_id | C | Exactly one of student/staff; M06 eligible holder |
| ID-IN-011 | ID-P-04 | staff reference | issued_id_cards.staff_id | C | Canonical staff identity; M07/08/09 eligibility |
| ID-IN-012 | ID-P-04 | holder search context | query only | O | Year/class/section or department/type; scoped |
| ID-IN-013 | ID-P-04 | required field readiness | derived from layout/holder | A | Missing required field blocks issuance |
| ID-IN-014 | ID-P-05 | approved template ID | issued_id_cards.template_id | R | Exact version; holder type match; approved/current eligibility |
| ID-IN-015 | ID-P-05 | issue date | issued_id_cards.issue_date | R | Explicit school date; not after expiry |
| ID-IN-016 | ID-P-05 | expiry date | issued_id_cards.expiry_date | O | >= issue date |
| ID-IN-017 | ID-P-05 | document number | issued_id_cards.document_no | A | Unique school-scoped immutable number |
| ID-IN-018 | ID-P-05 | snapshot | issued_id_cards.snapshot | A | Pinned allowed fields, media/template/renderer refs |
| ID-IN-019 | ID-P-05 | file ref | issued_id_cards.file_id | A | Private authorized artifact, checksum gap |
| ID-IN-020 | ID-P-06 | bulk holder IDs | operation input (mapping gap) | R | Unique exact holders; valid preview and permission |
| ID-IN-021 | ID-P-06 | preview fingerprint | operation receipt (mapping gap) | A | Exact selection/template/dates/source revision |
| ID-IN-022 | ID-P-07 | issued record ID | issued_id_cards.id | R | Authorized exact record; no current profile substitution |
| ID-IN-023 | ID-P-07 | replacement reason | shared audit / lineage gap | C | Mandatory for replacement; old ID linked |
| ID-CTX-001 | All applicable pages | school context | M05 actor/session; not client-authoritative | A | Server-derived school ID; deny cross-school access |
| ID-CTX-002 | All applicable pages | expected revision | shared concurrency contract; storage mapping gap if absent | C | Required mutable action; stale -> conflict, no write |
| ID-CTX-003 | All applicable pages | operation ID | shared idempotency receipt; canonical contract | C | Required issue/generate/apply/publish or retryable operation; same key/different payload -> conflict |
| ID-CTX-004 | All applicable pages | decision/reason | shared approval/audit where applicable | C | Nonblank reason for return, archive, cancel, correction; scoped authority |

## Action input and placement
| Function | Page | Action | Required action-specific context (from Step01) | Mapped registered fields (plus applicable CTX-001–004) |
| --- | --- | --- | --- | --- |
| ID-F-001 | ID-P-01 | read | holder type; state; search | ID-IN-002 |
| ID-F-002 | ID-P-01 | create | name; holder type; proposed layout | ID-IN-001, ID-IN-002, ID-IN-004, ID-IN-005, ID-IN-006 |
| ID-F-003 | ID-P-01 | clone | source template; new version | ID-IN-003 |
| ID-F-004 | ID-P-01 | archive | template; reason; revision | ID-IN-003 |
| ID-F-005 | ID-P-02 | edit | dimensions; allowed placeholder set; layout JSON | ID-IN-003, ID-IN-004, ID-IN-005, ID-IN-006 |
| ID-F-006 | ID-P-02 | read | school context; approved logo/profile refs | ID-IN-007 |
| ID-F-007 | ID-P-02 | preview | draft template; synthetic sample | ID-IN-003, ID-IN-008 |
| ID-F-008 | ID-P-02 | preview | template; holder ref; permission scope | ID-IN-003, ID-IN-008, ID-IN-010, ID-IN-011 |
| ID-F-009 | ID-P-03 | submit | template revision and layout fingerprint | ID-IN-003, ID-IN-004, ID-IN-005, ID-IN-006 |
| ID-F-010 | ID-P-03 | review | revision; decision; reason | ID-IN-003, ID-IN-009 |
| ID-F-011 | ID-P-04 | read | year/class/section; student query | ID-IN-010, ID-IN-012 |
| ID-F-012 | ID-P-04 | read | holder staff type; department/query | ID-IN-011, ID-IN-012 |
| ID-F-013 | ID-P-04 | validate | holder; template; dates; fields | ID-IN-010, ID-IN-011, ID-IN-013, ID-IN-014, ID-IN-015, ID-IN-016 |
| ID-F-014 | ID-P-05 | preview | holder; template; issue/expiry | ID-IN-010, ID-IN-011, ID-IN-014, ID-IN-015, ID-IN-016 |
| ID-F-015 | ID-P-05 | issue | holder; approved template; dates; operation ID | ID-IN-010, ID-IN-011, ID-IN-014, ID-IN-015, ID-IN-016, ID-IN-017, ID-IN-018 |
| ID-F-016 | ID-P-05 | render | issued ID; pinned layout/snapshot | ID-IN-022, ID-IN-018, ID-IN-019 |
| ID-F-017 | ID-P-05 | export | issued ID; authorization | ID-IN-022, ID-IN-019 |
| ID-F-018 | ID-P-06 | preview_bulk | template; holder IDs; dates | ID-IN-014, ID-IN-015, ID-IN-016, ID-IN-020 |
| ID-F-019 | ID-P-06 | issue_bulk | preview fingerprint; operation ID | ID-IN-014, ID-IN-015, ID-IN-016, ID-IN-020, ID-IN-021 |
| ID-F-020 | ID-P-06 | read | operation/receipt ID | ID-IN-021 |
| ID-F-021 | ID-P-07 | read_history | holder; document no; date | ID-IN-010, ID-IN-011, ID-IN-017, ID-IN-022 |
| ID-F-022 | ID-P-07 | reprint | issued ID; reason if policy | ID-IN-022, ID-IN-019 |
| ID-F-023 | ID-P-07 | replace | original card; reason; approved template; dates | ID-IN-022, ID-IN-023, ID-IN-014, ID-IN-015, ID-IN-016 |

## Error contract
INVALID_INPUT: field-level errors; FORBIDDEN: no sensitive data; CONFLICT: stale/duplicate; DEPENDENCY_UNAVAILABLE: source cannot verify; successful mutation returns authoritative revision/receipt. No write on failure.
